#!/usr/bin/env python3
from concurrent.futures import ThreadPoolExecutor
import json
import re
import signal
import time
from pathlib import Path

from deep_translator import GoogleTranslator, MyMemoryTranslator
import requests


COMMENT_RE = re.compile(r"\A(/\*.*?\*/\s*)", re.S)
LIQUID_TOKEN_RE = re.compile(r"(\{\{.*?\}\}|\{%.*?%\}|https?://\S+|dresslikemommy\.com|Dresslikemommy|DLM)", re.I | re.S)
HTML_TAG_RE = re.compile(r"(<!--.*?-->|<[^>]+>)", re.S)
HTML_ENTITY_RE = re.compile(r"&[a-zA-Z#0-9]+;")
PLACEHOLDER_TOKEN_RE = re.compile(
    r"(?:QZXTOKEN|DLMTOKEN)[A-Z0-9]*|__DLM[A-Z]*TOK\d+_+"
    r"|(?<![A-Za-z0-9])(?:QZ\d+(?:QZ|QX)[A-Z0-9]*|Q\d+QX[A-Z0-9]*|\d+QXZ\d*)(?![A-Za-z0-9])"
)
GOOGLE_ENDPOINT = "https://translate.googleapis.com/translate_a/single"
BATCH_SEPARATOR = "\n___DLMSEP___\n"
SPLIT_RE = re.compile(r"(\n{2,}|</p>|</li>|</tr>|<br\s*/?>)", re.I)
DEFAULT_CLEANUP_RULES_PATH = Path(__file__).resolve().parents[1] / "content" / "translation_cleanup_rules.json"

GOOGLE_TARGET_MAP = {
    "ar": "ar",
    "cs": "cs",
    "da": "da",
    "de": "de",
    "el": "el",
    "es": "es",
    "fi": "fi",
    "fr": "fr",
    "he": "iw",
    "hi": "hi",
    "hr-HR": "hr",
    "hu": "hu",
    "id": "id",
    "it": "it",
    "ja": "ja",
    "ko": "ko",
    "lt-LT": "lt",
    "nb": "no",
    "nl": "nl",
    "no": "no",
    "pl": "pl",
    "pt-BR": "pt",
    "pt-PT": "pt",
    "ro": "ro",
    "ro-RO": "ro",
    "ru": "ru",
    "sk-SK": "sk",
    "sl-SI": "sl",
    "sv": "sv",
    "th": "th",
    "tr": "tr",
    "vi": "vi",
    "zh-CN": "zh-CN",
    "zh-TW": "zh-TW",
}

MYMEMORY_SOURCE_CODE = "en-GB"
MYMEMORY_TARGET_MAP = {
    "ar": "ar-SA",
    "cs": "cs-CZ",
    "da": "da-DK",
    "de": "de-DE",
    "el": "el-GR",
    "es": "es-ES",
    "fi": "fi-FI",
    "fr": "fr-FR",
    "he": "iw-IL",
    "hi": "hi-IN",
    "id": "id-ID",
    "it": "it-IT",
    "ja": "ja-JP",
    "ko": "ko-KR",
    "nl": "nl-NL",
    "no": "no-NO",
    "pl": "pl-PL",
    "pt-BR": "pt-BR",
    "ro": "ro-RO",
    "ru": "ru-RU",
    "sv": "sv-SE",
    "th": "th-TH",
    "tr": "tr-TR",
    "vi": "vi-VN",
    "zh-CN": "zh-CN",
    "zh-TW": "zh-TW",
}


def read_shopify_json(path):
    raw = Path(path).read_text(encoding="utf-8")
    match = COMMENT_RE.match(raw)
    header = match.group(1) if match else ""
    body = raw[len(header):]
    return header, json.loads(body)


def write_shopify_json(path, header, data):
    payload = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    Path(path).write_text(f"{header}{payload}" if header else payload, encoding="utf-8")


def get_path(data, dotted):
    cur = data
    for part in dotted.split("."):
        if not isinstance(cur, dict) or part not in cur:
            raise KeyError(dotted)
        cur = cur[part]
    return cur


def set_path(data, dotted, value):
    cur = data
    parts = dotted.split(".")
    for part in parts[:-1]:
        if part not in cur or not isinstance(cur[part], dict):
            cur[part] = {}
        cur = cur[part]
    cur[parts[-1]] = value


def load_glossary(path):
    if not path:
        return []
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    # Sort longest first to avoid partial overlaps.
    return sorted(raw.items(), key=lambda item: len(item[0]), reverse=True)


def load_cleanup_rules(path):
    if not path:
        return {}
    cleanup_path = Path(path)
    if not cleanup_path.exists():
        return {}
    raw = json.loads(cleanup_path.read_text(encoding="utf-8"))
    return {
        locale: sorted(replacements.items(), key=lambda item: len(item[0]), reverse=True)
        for locale, replacements in raw.items()
    }


def htmlish_text(text):
    stripped = re.sub(r"<[^>]+>", " ", text)
    stripped = HTML_ENTITY_RE.sub(" ", stripped)
    return re.sub(r"\s+", " ", stripped).strip()


def markup_heavy_text(text):
    if not text:
        return False
    return (
        text.count("<a ") >= 3
        or text.count("href=") >= 3
        or text.count("style=") >= 3
        or ("<!--" in text and ("<a " in text or "style=" in text))
    )


BRAND_TERMS = ("Dress Like Mommy",)
TOKEN_AFTER_RE = re.compile(r"(QZXTOKEN\d{5}QXZ)(?=[^\W_])(?!QZXTOKEN)")
TOKEN_BEFORE_RE = re.compile(r"(?<=[^\W_])(?<!QXZ)(QZXTOKEN\d{5}QXZ)")


class _Replacements(list):
    """Token/value pairs plus which tokens were padded with a space on a side."""

    def __init__(self, *args):
        super().__init__(*args)
        self.pad_before = set()
        self.pad_after = set()


def _pad_tokens(protected, replacements):
    def after(match):
        replacements.pad_after.add(match.group(1))
        return match.group(1) + " "

    def before(match):
        replacements.pad_before.add(match.group(1))
        return " " + match.group(1)

    return TOKEN_BEFORE_RE.sub(before, TOKEN_AFTER_RE.sub(after, protected))


def _normalize_child_entries(cache):
    try:
        from ops.scripts.child_role_cache import normalize_child_entries
    except ImportError:
        from child_role_cache import normalize_child_entries
    return normalize_child_entries(cache)


class TranslationBackend:
    def __init__(
        self,
        cache_path,
        glossary_path=None,
        batch_size=40,
        pause_seconds=0.25,
        retries=3,
        request_timeout=20,
        batch_char_limit=3500,
        progress_interval=5,
        single_request_workers=6,
        cleanup_rules_path=DEFAULT_CLEANUP_RULES_PATH,
    ):
        self.cache_path = Path(cache_path)
        self.cache_path.parent.mkdir(parents=True, exist_ok=True)
        if self.cache_path.exists():
            self.cache = json.loads(self.cache_path.read_text(encoding="utf-8"))
        else:
            self.cache = {}
        # Plain "Child <size>" keys stay neutral; girl/boy wording only under role keys (child_role_cache.py).
        if _normalize_child_entries(self.cache):
            self._save_cache()
        self.glossary = load_glossary(glossary_path)
        self.cleanup_rules = load_cleanup_rules(cleanup_rules_path)
        self.batch_size = batch_size
        self.pause_seconds = pause_seconds
        self.retries = retries
        self.request_timeout = request_timeout
        self.batch_char_limit = batch_char_limit
        self.progress_interval = progress_interval
        self.single_request_workers = single_request_workers

    def _save_cache(self):
        _normalize_child_entries(self.cache)
        self.cache_path.write_text(json.dumps(self.cache, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    def _target_code(self, locale):
        return GOOGLE_TARGET_MAP.get(locale, locale)

    def _mymemory_target_code(self, locale):
        return MYMEMORY_TARGET_MAP.get(locale)

    @staticmethod
    def _contains_placeholder_tokens(value):
        if not isinstance(value, str):
            return False
        # Supplier image names can legitimately contain QZ-like fragments.
        without_urls = re.sub(r"https?://[^\s\"'<>]+", "", value)
        return bool(PLACEHOLDER_TOKEN_RE.search(without_urls))

    def _cache_value_is_valid(self, source, value):
        return (
            isinstance(value, str)
            and not self._contains_placeholder_tokens(value)
            and HTML_TAG_RE.findall(source) == HTML_TAG_RE.findall(value)
        )

    def _postprocess(self, locale, value):
        if not isinstance(value, str) or not value:
            return value

        cleaned = value
        for scope in ("all", locale):
            for source, target in self.cleanup_rules.get(scope, []):
                cleaned = cleaned.replace(source, target)
        return cleaned

    def _protect(self, text, locale):
        replacements = _Replacements()
        protected = text

        def token_for(value):
            token = f"QZXTOKEN{len(replacements):05d}QXZ"
            replacements.append((token, value))
            return token

        protected = HTML_TAG_RE.sub(lambda m: token_for(m.group(0)), protected)
        protected = LIQUID_TOKEN_RE.sub(lambda m: token_for(m.group(0)), protected)

        for source, locale_map in self.glossary:
            target = locale_map.get(locale)
            if not target or source not in protected:
                continue
            protected = protected.replace(source, token_for(target))

        # The store name is never translated ("Viste como mamá" reached Google titles).
        for brand in BRAND_TERMS:
            if brand in protected:
                protected = protected.replace(brand, token_for(brand))

        # A token glued to a word ("QZXTOKEN00001QXZHeight") is read by the
        # translator as one unknown word and its first letter stays untranslated
        # ("Halto", "Eda talla"). Separate it with a space; _restore removes it.
        protected = _pad_tokens(protected, replacements)

        return protected, replacements

    @staticmethod
    def _restore(text, replacements):
        restored = text
        pad_before = getattr(replacements, "pad_before", set())
        pad_after = getattr(replacements, "pad_after", set())
        for token, value in reversed(replacements):
            pattern = ("(?: )?" if token in pad_before else "") + re.escape(token) + ("(?: )?" if token in pad_after else "")
            restored = re.sub(pattern, lambda _m, v=value: v, restored)
        return restored

    def _restore_checked(self, protected, translated, replacements):
        """Reject damaged protection tokens before returning or caching a value."""
        if not isinstance(translated, str):
            raise ValueError("Translation response must be text")
        html_tokens = set()
        remaining = translated
        for token, value in replacements:
            if translated.count(token) != protected.count(token):
                raise ValueError("Translation changed a protected token count")
            if HTML_TAG_RE.fullmatch(value):
                html_tokens.add(token)
            remaining = remaining.replace(token, " ")
        # Prose and glossary terms may move for grammar; HTML structure may not.
        token_pattern = re.compile(r"QZXTOKEN\d{5}QXZ")
        before_html = [t for t in token_pattern.findall(protected) if t in html_tokens]
        after_html = [t for t in token_pattern.findall(translated) if t in html_tokens]
        if before_html != after_html:
            raise ValueError("Translation reordered protected HTML")
        if HTML_TAG_RE.search(remaining):
            raise ValueError("Translation introduced unprotected HTML")
        if PLACEHOLDER_TOKEN_RE.search(remaining):
            raise ValueError("Translation contains an unrecognized placeholder")
        return self._restore(translated, replacements)

    def _call_with_timeout(self, fn):
        if not hasattr(signal, "SIGALRM"):
            return fn()

        def _raise_timeout(signum, frame):
            raise TimeoutError("translation request timed out")

        previous = signal.getsignal(signal.SIGALRM)
        signal.signal(signal.SIGALRM, _raise_timeout)
        signal.alarm(self.request_timeout)
        try:
            return fn()
        finally:
            signal.alarm(0)
            signal.signal(signal.SIGALRM, previous)

    def _split_long_text(self, text, limit=4000):
        if len(text) <= limit:
            return [text]

        parts = SPLIT_RE.split(text)
        chunks = []
        current = ""
        for part in parts:
            if not part:
                continue
            if len(current) + len(part) <= limit:
                current += part
                continue
            if current:
                chunks.append(current)
                current = ""
            while len(part) > limit:
                cut = part.rfind(" ", 0, limit)
                if cut <= 0:
                    cut = limit
                chunks.append(part[:cut])
                part = part[cut:]
            current = part
        if current:
            chunks.append(current)
        return chunks

    def _http_translate_batch(self, locale, prepared_texts):
        response = requests.post(
            GOOGLE_ENDPOINT,
            data={
                "client": "gtx",
                "sl": "en",
                "tl": self._target_code(locale),
                "dt": "t",
                "q": BATCH_SEPARATOR.join(prepared_texts),
            },
            timeout=self.request_timeout,
        )
        response.raise_for_status()
        payload = response.json()
        translated = "".join(part[0] for part in payload[0])
        parts = translated.split(BATCH_SEPARATOR)
        if len(parts) != len(prepared_texts):
            raise ValueError(f"Unexpected translation batch size for locale {locale}: {len(parts)} != {len(prepared_texts)}")
        return parts

    def _iter_batches(self, texts):
        batch = []
        batch_chars = 0
        for text in texts:
            text_len = len(text)
            projected = batch_chars + text_len + (len(BATCH_SEPARATOR) if batch else 0)
            if batch and (len(batch) >= self.batch_size or projected > self.batch_char_limit):
                yield batch
                batch = []
                batch_chars = 0
            batch.append(text)
            batch_chars += text_len + (len(BATCH_SEPARATOR) if len(batch) > 1 else 0)
        if batch:
            yield batch

    def _translate_core(self, translator, text, locale):
        if not text:
            return text
        lead = re.match(r"^\s*", text).group(0)
        trail = re.search(r"\s*$", text).group(0)
        core = text[len(lead): len(text) - len(trail) if trail else len(text)]
        if not core:
            return text
        protected, replacements = self._protect(core, locale)
        segments = self._split_long_text(protected)
        translated = "".join(translator.translate(segment) for segment in segments)
        return f"{lead}{self._restore_checked(protected, translated, replacements)}{trail}"

    def _http_translate_oversized(self, locale, protected):
        """Translate protected long-form copy with a timeout per segment.

        A single timeout around the complete document is too short for bodies
        containing large size-chart tables. Keeping each protected segment in
        the existing POST path preserves retry behavior while giving every
        network request its own bounded timeout.
        """
        translated_segments = []
        for segment in self._split_long_text(protected):
            translated_segment = None
            for attempt in range(1, self.retries + 1):
                try:
                    translated_segment = self._http_translate_batch(locale, [segment])[0]
                    break
                except Exception:
                    if attempt >= self.retries:
                        raise
                    time.sleep(min(3.0, 0.6 * attempt))
            translated_segments.append(translated_segment)
        return "".join(translated_segments)

    def _translate_single_uncached(self, locale, text, save=True, skip_http_batch=False):
        locale_cache = self.cache.setdefault(locale, {})
        if text in locale_cache:
            cached = locale_cache[text]
            if self._cache_value_is_valid(text, cached):
                cleaned_cached = self._postprocess(locale, cached)
                if cleaned_cached != cached:
                    locale_cache[text] = cleaned_cached
                    if save:
                        self._save_cache()
                return cleaned_cached
            locale_cache.pop(text, None)

        lead = re.match(r"^\s*", text).group(0)
        trail = re.search(r"\s*$", text).group(0)
        core = text[len(lead): len(text) - len(trail) if trail else len(text)]
        if not core:
            return text
        protected, replacements = self._protect(core, locale)

        for attempt in range(1, self.retries + 1):
            try:
                if not skip_http_batch and len(protected) <= self.batch_char_limit:
                    translated_core = self._http_translate_batch(locale, [protected])[0]
                elif not skip_http_batch:
                    translated_core = self._http_translate_oversized(locale, protected)
                else:
                    translator = GoogleTranslator(source="en", target=self._target_code(locale))
                    translated_core = "".join(translator.translate(segment) for segment in self._split_long_text(protected))
                translated = f"{lead}{self._restore_checked(protected, translated_core, replacements)}{trail}"
                translated = self._postprocess(locale, translated)
                locale_cache[text] = translated
                if save:
                    self._save_cache()
                if self.pause_seconds:
                    time.sleep(self.pause_seconds)
                return translated
            except Exception:
                if attempt >= self.retries:
                    break
                time.sleep(min(3.0, 0.6 * attempt))

        translator = GoogleTranslator(source="en", target=self._target_code(locale))
        try:
            translated = self._call_with_timeout(lambda: self._translate_core(translator, text, locale))
        except Exception:
            try:
                target = self._mymemory_target_code(locale)
                if not target:
                    raise ValueError(f"No MyMemory locale mapping for {locale}")
                fallback = MyMemoryTranslator(source=MYMEMORY_SOURCE_CODE, target=target)
                translated = self._call_with_timeout(lambda: self._translate_core(fallback, text, locale))
            except Exception:
                locale_cache[text] = None
                if save:
                    self._save_cache()
                return None
        translated = self._postprocess(locale, translated)
        locale_cache[text] = translated
        if save:
            self._save_cache()
        return translated

    def translate_text(self, locale, text):
        return self._translate_single_uncached(locale, text)

    def translate_many(self, locale, texts, progress_label=None):
        locale_cache = self.cache.setdefault(locale, {})
        cache_dirty = False
        missing = []
        order = []
        for text in texts:
            order.append(text)
            cached = locale_cache.get(text)
            cache_hit = (
                text in locale_cache
                and self._cache_value_is_valid(text, cached)
            )
            if cache_hit:
                cleaned_cached = self._postprocess(locale, cached)
                if cleaned_cached != cached:
                    locale_cache[text] = cleaned_cached
                    cache_dirty = True
            else:
                locale_cache.pop(text, None)
                missing.append(text)

        if cache_dirty:
            self._save_cache()

        original_missing = len(missing)
        oversized = [text for text in missing if len(text) > 4500]
        for idx, text in enumerate(oversized, start=1):
            locale_cache[text] = self._translate_single_uncached(locale, text, save=False)
            should_checkpoint = idx == 1 or idx % self.progress_interval == 0 or idx == len(oversized)
            if should_checkpoint:
                self._save_cache()
            if progress_label and should_checkpoint:
                completed = original_missing - len([item for item in missing if item not in locale_cache])
                print(
                    f"[progress] {progress_label} oversized={idx}/{len(oversized)} "
                    f"completed={completed}/{original_missing} cache={len(locale_cache)}",
                    flush=True,
                )
        missing = [text for text in missing if text not in locale_cache]

        if missing:
            batches = list(self._iter_batches(missing))
            processed = original_missing - len(missing)
            for batch_index, batch in enumerate(batches, start=1):
                prepared = []
                batch_replacements = []
                for text in batch:
                    lead = re.match(r"^\s*", text).group(0)
                    trail = re.search(r"\s*$", text).group(0)
                    core = text[len(lead): len(text) - len(trail) if trail else len(text)]
                    protected, replacements = self._protect(core, locale)
                    prepared.append((lead, protected, trail))
                    batch_replacements.append(replacements)

                translated_batch = None
                for attempt in range(1, self.retries + 1):
                    try:
                        translated_batch = self._http_translate_batch(locale, [item[1] for item in prepared])
                        if not isinstance(translated_batch, list) or len(translated_batch) != len(batch):
                            raise ValueError("Unexpected translation batch size")
                        # Validate the entire batch before any successful cache write.
                        translated_batch = [
                            self._restore_checked(item[1], translated, replacements)
                            for translated, item, replacements in zip(translated_batch, prepared, batch_replacements)
                        ]
                        break
                    except Exception:
                        if attempt >= self.retries:
                            translated_batch = None
                            break
                        time.sleep(min(3.0, 0.6 * attempt))

                if not isinstance(translated_batch, list) or len(translated_batch) != len(batch):
                    workers = min(self.single_request_workers, len(batch))
                    with ThreadPoolExecutor(max_workers=workers) as executor:
                        translated_batch = list(
                            executor.map(
                                lambda text: self._translate_single_uncached(
                                    locale,
                                    text,
                                    save=False,
                                    skip_http_batch=True,
                                ),
                                batch,
                            )
                        )
                    for text, translated in zip(batch, translated_batch):
                        locale_cache[text] = translated
                else:
                    for text, translated, prepared_item, replacements in zip(batch, translated_batch, prepared, batch_replacements):
                        lead, _, trail = prepared_item
                        locale_cache[text] = self._postprocess(
                            locale,
                            f"{lead}{translated}{trail}",
                        )

                self._save_cache()
                if self.pause_seconds:
                    time.sleep(self.pause_seconds)
                processed += len(batch)
                if progress_label and (
                    batch_index == 1
                    or batch_index % self.progress_interval == 0
                    or batch_index == len(batches)
                ):
                    print(
                        f"[progress] {progress_label} batch={batch_index}/{len(batches)} "
                        f"completed={processed}/{original_missing} cache={len(locale_cache)}",
                        flush=True,
                    )

        return {text: locale_cache[text] for text in order}
