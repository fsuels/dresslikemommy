#!/usr/bin/env python3
"""Run as a script: python3 ops/tests/test_ceo_worktree_locale_note.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import ceo_worktree as cw  # noqa: E402


def main() -> int:
    # No locale file in the commit: the result stays exactly {"pushed": sha}.
    assert cw.locale_release_note(["snippets/a.liquid", "ops/AGENT_WORKLOG.md"]) == {}
    assert cw.locale_release_note([]) == {}
    # Only locales/*.json count (not a schema note or a file merely named like a locale elsewhere).
    assert cw.locale_release_note(["ops/locales/es.json", "locales/README.md"]) == {}
    note = cw.locale_release_note(["locales/fr.json", "snippets/a.liquid", "locales/es.json"])
    assert note["locales_changed"] == ["locales/es.json", "locales/fr.json"]
    assert "sync-locales --apply" in note["release_not_done_until"]
    assert "locales in sync" in note["release_not_done_until"]
    print("PASS test_ceo_worktree_locale_note (5 checks)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
