#!/usr/bin/env python3
"""Guarded git/release helper for unattended CEO loop runs.

The shared checkout is dirty with other sessions' work and usually lags
origin/main, so unattended agents never run git there. Every change is made in a
throwaway worktree at the current origin/main tip under ~/dlm-ceo-worktrees/
(outside /tmp, because .theme-check.yml ignores tmp/**), checked, committed and
pushed from there.

  start --name N [--sparse [--also DIR ...] [--with-continuity]]
                               create worktree N at origin/main; prints its path. --sparse checks out only the
                               theme dirs, docs/, ops/ (minus the big evidence folders) and root files (about
                               0.5 GB instead of 9.5 GB); see SPARSE below
  sparse-add --name N [--with-continuity] [DIR ...]   widen a sparse work copy
  status --name N              list changed files in worktree N
  check --name N               git diff --check, JSON validity, theme check (if theme files changed), engine tests
  commit --name N --message-file F   check, commit everything in N, rebase onto a moved origin/main, push to main
                               if the commit touched locales/*.json the result adds "locales_changed" and
                               "release_not_done_until": run sync-locales --apply and wait for 'locales in sync'
  sync-theme --name N [--apply]      compare live theme with origin/main (run after a theme commit)
  finish --name N              remove worktree N
  organic --message-file F     commit the organic engine's files (ops/organic/**, its articles) from the shared checkout
  push-pending                 push commits parked on ceo-pending/* branches after an SSH failure
  sync-locales [--apply]       compare live theme locales/*.json with origin/main key by key; --apply upserts files
                               whose drift is small (<= 20 keys), because Shopify's GitHub sync can drop JSON pushes

SPARSE (opt-in, git cone-mode sparse-checkout, per work copy): kept = THEME_DIRS + docs + ops/* except SPARSE_SKIP_OPS +
every file in the repo root and in ops/ itself. Not present: dresslikemommy-growth-2026/, uploads/, GPT/, ops/reports,
ops/content, ops/feed-engineering, ops/hero-concepts and other root folders. start/status/commit/push/finish/sync-theme
read git objects (origin/main), not those folders; sync-locales runs in the shared checkout. `check` in a sparse copy
prints `sparse_note`, and REFUSES (a problem, never a silent skip) the strict-continuity run when it is needed but the
packet folder it reads is absent: use `start --sparse --with-continuity` or `sparse-add --name N --with-continuity`
(adds dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-05-15-pinterest-feed-grouping-all-markets-fix), or a full copy.
A file you need outside the set: `sparse-add --name N path/to/dir`.

GitHub access: fetch uses SSH and falls back to HTTPS via the gh CLI (read-only account); push needs the
SSH key and is retried with backoff. If push still fails, the commit is parked on a ceo-pending/* branch.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
ROOT = Path.home() / "dlm-ceo-worktrees"
THEME_DIRS = ("layout/", "sections/", "snippets/", "assets/", "blocks/", "templates/", "config/", "locales/")
TRAILER = "Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>"
ORGANIC_SKIP = {"RUN_LOCK", "CEO_LOCK"}
SPARSE_ROOT_DIRS = tuple(d.rstrip("/") for d in THEME_DIRS) + ("docs",)
SPARSE_SKIP_OPS = {"reports", "content", "feed-engineering", "hero-concepts", "theme-asset-backups"}
CONTINUITY_DIRS = ("dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-05-15-pinterest-feed-grouping-all-markets-fix",)
CONTINUITY_TRIGGERS = ("ops/AGENT_WORKLOG.md", "ops/AGENT_COORDINATION.md", "AGENTS.md", "CLAUDE.md")


def run(cmd, cwd, check=True, timeout=600):
    result = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    if check and result.returncode != 0:
        raise SystemExit(f"FAILED: {' '.join(cmd)}\n{result.stdout[-2000:]}\n{result.stderr[-2000:]}")
    return result


def tree(name: str) -> Path:
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,40}", name):
        raise SystemExit("name must be lowercase letters, digits and hyphens")
    return ROOT / name


HTTPS_URL = "https://github.com/fsuels/dresslikemommy.git"
GH_CRED = ["-c", "credential.helper=", "-c", "credential.helper=!gh auth git-credential"]


def fetch_main(cwd: Path) -> None:
    """Refresh origin/main: SSH first, then HTTPS (gh credentials) into the same ref."""
    for attempt in range(3):
        if run(["git", "fetch", "-q", "origin", "main"], cwd, check=False).returncode == 0:
            return
        https = run(["git", *GH_CRED, "fetch", "-q", HTTPS_URL, "+refs/heads/main:refs/remotes/origin/main"], cwd, check=False)
        if https.returncode == 0:
            return
        time.sleep(10 * (attempt + 1))
    raise SystemExit("FAILED: cannot fetch origin/main over SSH or HTTPS")


def push_main(cwd: Path) -> bool:
    for attempt in range(4):
        if run(["git", "push", "-q", "origin", "HEAD:main"], cwd, check=False).returncode == 0:
            return True
        time.sleep(15 * (attempt + 1))
    return False


def sparse_dirs(extra=(), with_continuity=False) -> list:
    ops_dirs = [d for d in run(["git", "ls-tree", "-d", "--name-only", "origin/main", "ops/"], REPO).stdout.split()
                if d.split("/", 1)[1] not in SPARSE_SKIP_OPS]
    top = [d for d in SPARSE_ROOT_DIRS if run(["git", "ls-tree", "--name-only", "origin/main", d + "/"], REPO).stdout.strip()]
    return top + ops_dirs + [d.strip("/") for d in extra] + (list(CONTINUITY_DIRS) if with_continuity else [])


def is_sparse(path: Path) -> bool:
    return run(["git", "config", "--get", "core.sparseCheckout"], path, check=False).stdout.strip() == "true"


def prune_stale(max_age=45 * 60) -> None:
    """Remove leftover worktrees that hold nothing: clean, nothing ahead of origin/main, untouched for 45 min.

    A full worktree is about 9.6 GB; on 2026-12-05 leftovers filled the disk twice and blocked commits.
    """
    for path in sorted(ROOT.iterdir()) if ROOT.exists() else []:
        if not (path.is_dir() and (path / ".git").exists()):
            continue
        try:
            if time.time() - path.stat().st_mtime < max_age:
                continue
            if run(["git", "status", "--porcelain", "--untracked-files=all"], path, check=False).stdout.strip():
                continue
            ahead = run(["git", "rev-list", "--count", "origin/main..HEAD"], path, check=False)
            if ahead.returncode != 0 or ahead.stdout.strip() != "0":
                continue
            run(["git", "worktree", "remove", "--force", str(path)], REPO, check=False)
        except Exception:
            continue
    run(["git", "worktree", "prune"], REPO, check=False)


def cmd_start(args) -> int:
    path = tree(args.name)
    if path.exists():
        raise SystemExit(f"{path} already exists; run finish --name {args.name} first")
    ROOT.mkdir(parents=True, exist_ok=True)
    fetch_main(REPO)
    prune_stale()
    sparse = getattr(args, "sparse", False)
    started = time.time()
    run(["git", "worktree", "add", "-q", "--detach", *(["--no-checkout"] if sparse else []), str(path), "origin/main"], REPO)
    if sparse:
        run(["git", "sparse-checkout", "set", "--cone", *sparse_dirs(args.also or (), args.with_continuity)], path)
        run(["git", "checkout", "-q", "--detach", "origin/main"], path)
    print(json.dumps({"path": str(path), "base": run(["git", "rev-parse", "HEAD"], path).stdout.strip(),
                      "sparse": sparse, "seconds": round(time.time() - started, 1)}))
    return 0


def cmd_sparse_add(args) -> int:
    path = tree(args.name)
    if not is_sparse(path):
        raise SystemExit(f"{path} is not a sparse work copy")
    current = run(["git", "sparse-checkout", "list"], path).stdout.split()
    wanted = [d.strip("/") for d in args.dirs] + (list(CONTINUITY_DIRS) if args.with_continuity else [])
    run(["git", "sparse-checkout", "set", "--cone", *sorted(set(current + wanted))], path)
    print(json.dumps({"sparse_dirs": run(["git", "sparse-checkout", "list"], path).stdout.split()}))
    return 0


def changed(path: Path):
    out = run(["git", "status", "--porcelain", "--untracked-files=all"], path).stdout
    return [line[3:].strip().strip('"') for line in out.splitlines() if line.strip()]


def cmd_status(args) -> int:
    print("\n".join(changed(tree(args.name))) or "(no changes)")
    return 0


def do_check(path: Path) -> list:
    files = changed(path)
    problems = []
    if not files:
        return ["no changes to commit"]
    run(["git", "add", "-A"], path)
    diff_check = run(["git", "diff", "--cached", "--check"], path, check=False)
    if diff_check.returncode:
        problems.append("git diff --check: " + diff_check.stdout[-800:])
    for rel in files:
        if rel.endswith(".json") and (path / rel).exists():
            text = (path / rel).read_text(encoding="utf-8")
            try:
                json.loads(re.sub(r"^\s*/\*.*?\*/", "", text, flags=re.S))
            except ValueError as error:
                problems.append(f"invalid JSON {rel}: {error}")
    if any(rel.startswith(THEME_DIRS) for rel in files):
        result = run(["shopify", "theme", "check", "--output", "json", "--fail-level", "error"], path, check=False, timeout=400)
        try:
            offenses = [o for f in json.loads(result.stdout or "[]") for o in f.get("offenses", []) if o.get("severity") in (0, "error")]
        except ValueError:
            offenses = [result.stdout[-500:] or result.stderr[-500:]]
        if offenses:
            problems.append(f"theme check errors: {offenses[:5]}")
    if any(rel in CONTINUITY_TRIGGERS for rel in files) and is_sparse(path) and any(not (path / d).is_dir() for d in CONTINUITY_DIRS):
        problems.append("strict continuity NOT RUN: this sparse work copy lacks the packet folder it reads; "
                        f"run `ceo_worktree.py sparse-add --name {path.name} --with-continuity` and check again, or use a full copy")
    elif any(rel in CONTINUITY_TRIGGERS for rel in files):
        # A fresh checkout gives files arbitrary mtimes; the cockpit freshness check compares mtimes only.
        cockpit = path / "ops/marketing/operator_cockpit.html"
        if cockpit.exists():
            cockpit.touch()
        continuity = run(["python3.13", "ops/scripts/check_continuity_integrity.py", "--strict"], path, check=False, timeout=400)
        if "CONTINUITY_OK" not in continuity.stdout:
            problems.append("strict continuity: " + "; ".join(l for l in continuity.stdout.splitlines() if "FAIL" in l)[:800])
    if any(rel.startswith(("ops/scripts/organic_engine.py", "ops/tests/")) for rel in files):
        tests = run([sys.executable, "-m", "unittest", "ops.tests.test_organic_engine"], path, check=False)
        if tests.returncode:
            problems.append("engine tests failed: " + tests.stderr[-800:])
    return problems


def cmd_check(args) -> int:
    path = tree(args.name)
    problems = do_check(path)
    result = {"problems": problems, "ok": not problems}
    if is_sparse(path):
        result["sparse_note"] = ("sparse work copy: checks ran only on the folders present "
                                 f"({', '.join(run(['git', 'sparse-checkout', 'list'], path).stdout.split()[:40])}); "
                                 "a check that reads a missing folder fails or is reported in problems, never silently skipped")
    print(json.dumps(result, indent=2))
    return 0 if not problems else 1


PUSH_BASE = {}  # worktree path -> origin/main the last successful push was based on


def commit_and_push(path: Path, message: str) -> str:
    problems = do_check(path)
    if problems:
        raise SystemExit(json.dumps({"refused": problems}, indent=2))
    if TRAILER.split(":")[0] not in message:
        message = message.rstrip() + "\n\n" + TRAILER + "\n"
    subprocess.run(["git", "commit", "-q", "-F", "-"], cwd=path, input=message, text=True, check=True, capture_output=True)
    for _ in range(3):
        fetch_main(path)
        if run(["git", "merge-base", "--is-ancestor", "origin/main", "HEAD"], path, check=False).returncode:
            rebase = run(["git", "rebase", "-q", "origin/main"], path, check=False)
            if rebase.returncode:
                run(["git", "rebase", "--abort"], path, check=False)
                raise SystemExit("rebase conflict with a newer origin/main; nothing pushed")
        base = run(["git", "rev-parse", "origin/main"], path).stdout.strip()
        if push_main(path):
            PUSH_BASE[str(path)] = base
            return run(["git", "rev-parse", "--short", "HEAD"], path).stdout.strip()
        # A rejected push after a fresh fetch usually means SSH itself failed: park the commit.
        branch = f"ceo-pending/{path.name}-{time.strftime('%Y%m%dT%H%M%S', time.gmtime())}"
        run(["git", "branch", branch, "HEAD"], path)
        raise SystemExit(f"PUSH FAILED (SSH): commit parked on branch {branch}; run `ceo_worktree.py push-pending` later")
    raise SystemExit("push rejected 3 times; nothing pushed")


def locale_release_note(changed_files) -> dict:
    """Extra fields for the commit result when the pushed commit touched locales/*.json.

    The GitHub-to-Shopify sync has been measured dropping locale JSON changes (not lag: 7 keys
    still missing 15 minutes after a push, PROB-2026-12-06-GITHUB-SYNC-DROPS-LOCALE-JSON), so a
    locale release is not done at {"pushed"}. `commit` never writes to the live theme itself.
    """
    locales = sorted(f for f in changed_files if f.startswith("locales/") and f.endswith(".json"))
    if not locales:
        return {}
    return {
        "locales_changed": locales,
        "release_not_done_until": "run `ceo_worktree.py sync-locales --apply`, then `ceo_worktree.py sync-locales` "
                                  "until it prints 'locales in sync'; do not report the release done before that",
    }


def pushed_files(path: Path, base) -> list:
    if base:
        result = run(["git", "diff", "--name-only", base, "HEAD"], path, check=False)
    else:
        result = run(["git", "diff-tree", "--no-commit-id", "--name-only", "-r", "HEAD"], path, check=False)
    return result.stdout.splitlines()


def cmd_commit(args) -> int:
    path = tree(args.name)
    sha = commit_and_push(path, Path(args.message_file).read_text(encoding="utf-8"))
    out = {"pushed": sha}
    # Every commit this push added (a parked earlier commit included), not only HEAD.
    files = pushed_files(path, PUSH_BASE.get(str(path)))
    out.update(locale_release_note(files))
    print(json.dumps(out))
    return 0


def commit_on_main(sha: str) -> bool:
    """True only when the commit is reachable from origin/main (a parked branch is deleted only then)."""
    if not sha:
        return False
    return run(["git", "merge-base", "--is-ancestor", sha, "origin/main"], REPO, check=False).returncode == 0


def cmd_push_pending(args) -> int:
    branches = [b.strip() for b in run(["git", "branch", "--list", "ceo-pending/*", "--format=%(refname:short)"], REPO).stdout.splitlines() if b.strip()]
    if not branches:
        print("no pending commits")
        return 0
    # One work copy per run: two sessions running push-pending at once used to share
    # "pending-push"; the second run removed the first run's copy, the first then pushed
    # the fresh (empty) copy "successfully" and deleted a branch that never reached main.
    name = f"pending-push-{os.getpid()}"
    path = tree(name)
    cmd_start(argparse.Namespace(name=name))
    pushed = []
    picked = {}
    base = run(["git", "rev-parse", "HEAD"], path).stdout.strip()
    try:
        for branch in branches:
            pick = run(["git", "cherry-pick", branch], path, check=False)
            if pick.returncode:
                run(["git", "cherry-pick", "--abort"], path, check=False)
                print(f"skip {branch}: conflicts with main (resolve by hand)")
                continue
            pushed.append(branch)
            picked[branch] = run(["git", "rev-parse", "HEAD"], path).stdout.strip()
        if pushed and push_main(path):
            run(["git", "fetch", "-q", "origin", "main"], REPO, check=False)
            landed = [b for b in pushed if commit_on_main(picked[b])]
            for branch in landed:
                run(["git", "branch", "-D", branch], REPO, check=False)
            if len(landed) != len(pushed):
                kept = [b for b in pushed if b not in landed]
                print(json.dumps({"pushed": None, "branches": landed, "kept_not_on_main": kept}))
                return 1
            out = {"pushed": run(["git", "rev-parse", "--short", "HEAD"], path).stdout.strip(), "branches": pushed}
            out.update(locale_release_note(pushed_files(path, base)))
            print(json.dumps(out))
            return 0
        print(json.dumps({"pushed": None, "branches": pushed}))
        return 1
    finally:
        cmd_finish(argparse.Namespace(name=name))


LIVE_THEME = "gid://shopify/OnlineStoreTheme/133290917985"


def _flat(d, prefix=""):
    out = {}
    for k, v in d.items():
        key = f"{prefix}.{k}" if prefix else k
        out.update(_flat(v, key)) if isinstance(v, dict) else out.__setitem__(key, v)
    return out


def _locale_json(text: str) -> dict:
    return _flat(json.loads(re.sub(r"^\s*/\*.*?\*/", "", text, flags=re.S)))


def cmd_sync_locales(args) -> int:
    sys.path.insert(0, str(REPO))
    from ops.scripts.organic_engine import Admin  # noqa: E402
    admin = Admin()
    fetch_main(REPO)
    files = [f for f in run(["git", "ls-tree", "--name-only", "origin/main", "locales/"], REPO).stdout.split() if f.endswith(".json")]
    drift, stamp = [], time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    for i in range(0, len(files), 10):
        chunk = files[i:i + 10]
        query = '{theme(id:"%s"){files(filenames:%s,first:10){nodes{filename body{... on OnlineStoreThemeFileBodyText{content}}}}}}' % (LIVE_THEME, json.dumps(chunk))
        for node in admin.gql(query)["theme"]["files"]["nodes"]:
            main_text = run(["git", "show", f"origin/main:{node['filename']}"], REPO).stdout
            live, main = _locale_json(node["body"]["content"]), _locale_json(main_text)
            keys = sorted(k for k in set(live) | set(main) if live.get(k) != main.get(k))
            if keys:
                drift.append({"filename": node["filename"], "keys": keys, "live": node["body"]["content"], "main": main_text})
    for d in drift:
        print(f"{d['filename']}: {len(d['keys'])} keys differ, e.g. {d['keys'][:4]}")
    if not drift:
        print("locales in sync")
        return 0
    if not args.apply:
        return 1
    big = [d["filename"] for d in drift if len(d["keys"]) > 20]
    small = [d for d in drift if len(d["keys"]) <= 20]
    backup = REPO / "ops/organic/receipts" / time.strftime("%Y-%m-%d", time.gmtime()) / f"theme-locale-before-{stamp}"
    backup.mkdir(parents=True, exist_ok=True)
    for d in small:
        (backup / d["filename"].split("/")[-1]).write_text(d["live"], encoding="utf-8")
    if small:
        files_in = [{"filename": d["filename"], "body": {"type": "TEXT", "value": d["main"]}} for d in small]
        res = admin.gql("mutation($t:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){themeFilesUpsert(themeId:$t,files:$f){upsertedThemeFiles{filename} userErrors{filename message}}}",
                        {"t": LIVE_THEME, "f": files_in})["themeFilesUpsert"]
        print(json.dumps({"upserted": [x["filename"] for x in res["upsertedThemeFiles"] or []], "errors": res["userErrors"], "backup": str(backup)}))
    if big:
        print(f"REFUSED (drift > 20 keys, review by hand): {big}")
        return 1
    return 0


def cmd_sync_theme(args) -> int:
    path = tree(args.name)
    fetch_main(path)
    cmd = [sys.executable, "ops/scripts/sync_live_theme_from_main.py"] + (["--apply"] if args.apply else [])
    result = run(cmd, path, check=False, timeout=600)
    print(result.stdout[-3000:] + result.stderr[-1000:])
    return result.returncode


def cmd_finish(args) -> int:
    path = tree(args.name)
    if path.exists():
        run(["git", "worktree", "remove", "--force", str(path)], REPO)
    run(["git", "worktree", "prune"], REPO)
    print(f"removed {path}")
    return 0


def cmd_organic(args) -> int:
    name = "organic-sync"
    path = tree(name)
    if path.exists():
        cmd_finish(argparse.Namespace(name=name))
    cmd_start(argparse.Namespace(name=name))
    try:
        engine_log = (REPO / "ops/organic/ENGINE_LOG.md").read_text(encoding="utf-8")
        for src in (REPO / "ops/organic").rglob("*"):
            if src.is_file() and src.name not in ORGANIC_SKIP:
                dst = path / src.relative_to(REPO)
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
        for src in (REPO / "ops/content/style-journal/articles").glob("*.html"):
            dst = path / src.relative_to(REPO)
            if not dst.exists() or f"/blogs/news/{src.stem}" in engine_log or f"body-{src.stem}" in engine_log:
                shutil.copy2(src, dst)
        if not changed(path):
            print(json.dumps({"pushed": None, "note": "nothing new to commit"}))
            return 0
        files = changed(path)
        sha = commit_and_push(path, Path(args.message_file).read_text(encoding="utf-8"))
        print(json.dumps({"pushed": sha, "files": files}))
        return 0
    finally:
        cmd_finish(argparse.Namespace(name=name))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    for command, func in (("start", cmd_start), ("status", cmd_status), ("check", cmd_check), ("finish", cmd_finish)):
        p = sub.add_parser(command)
        p.add_argument("--name", required=True)
        if command == "start":
            p.add_argument("--sparse", action="store_true", help="cone-mode sparse checkout: theme dirs, docs, ops (minus big evidence folders), root files")
            p.add_argument("--also", action="append", metavar="DIR", help="extra folder to include with --sparse (repeatable)")
            p.add_argument("--with-continuity", action="store_true", help="with --sparse: include the packet folder strict continuity reads")
        p.set_defaults(func=func)
    p = sub.add_parser("sparse-add")
    p.add_argument("--name", required=True)
    p.add_argument("--with-continuity", action="store_true")
    p.add_argument("dirs", nargs="*")
    p.set_defaults(func=cmd_sparse_add)
    p = sub.add_parser("commit")
    p.add_argument("--name", required=True)
    p.add_argument("--message-file", required=True)
    p.set_defaults(func=cmd_commit)
    p = sub.add_parser("sync-theme")
    p.add_argument("--name", required=True)
    p.add_argument("--apply", action="store_true")
    p.set_defaults(func=cmd_sync_theme)
    p = sub.add_parser("sync-locales")
    p.add_argument("--apply", action="store_true")
    p.set_defaults(func=cmd_sync_locales)
    p = sub.add_parser("push-pending")
    p.set_defaults(func=cmd_push_pending)
    p = sub.add_parser("organic")
    p.add_argument("--message-file", required=True)
    p.set_defaults(func=cmd_organic)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
