"""TranslatorLAB model manifest v1. Offline checks only. Python 3.10+."""
import json
from pathlib import Path
import re
import sys

FIELDS = {"Id", "Revision", "Adapter", "Author", "License", "Languages", "Bytes", "Sha256", "Urls"}
SEG = r"[a-zA-Z0-9_][a-zA-Z0-9._-]{0,150}"
SOURCE = re.compile(rf"https://(?:huggingface\.co/{SEG}/{SEG}/resolve/[0-9a-f]{{40}}/|github\.com/{SEG}/{SEG}/releases/download/{SEG}/){SEG}\.gguf")


def unique(pairs):
    data = dict(pairs)
    if len(data) != len(pairs):
        raise ValueError("Duplicate fields")
    return data


def validate(path):
    m = json.loads(path.read_text("utf-8-sig"), object_pairs_hook=unique)
    if set(m) != FIELDS or m["Adapter"] != "hy-mt2-gguf-v1":
        raise ValueError("Expected the exact model v1 fields and adapter")
    if not re.fullmatch("[a-z0-9][a-z0-9-]{1,47}", m["Id"]) or path.stem != m["Id"]:
        raise ValueError("Name the file after the model ID")
    for name, limit in (("Revision", 2147483647), ("Bytes", 32 * 1024**3)):
        if type(m[name]) is not int or not 1 <= m[name] <= limit:
            raise ValueError(name)
    if not re.fullmatch("[0-9a-f]{64}", m["Sha256"]):
        raise ValueError("Expected lowercase SHA-256")
    for field in ("Author", "License"):
        if not re.fullmatch(r"[A-Za-z0-9 ._+-]{1,64}", m[field]) or not m[field].strip():
            raise ValueError(field)
    langs = m["Languages"]
    if not isinstance(langs, list) or not 1 <= len(langs) <= 40 or not all(re.fullmatch(r"multilingual|[a-z]{2,3}(-[A-Z]{2})?", lang) for lang in langs):
        raise ValueError("Use language codes or multilingual")
    urls = m["Urls"]
    if not isinstance(urls, list) or not 1 <= len(urls) <= 4 or not all(SOURCE.fullmatch(url) for url in urls):
        raise ValueError("Use a pinned Hugging Face file or a GitHub release asset")
    return m


if __name__ == "__main__":
    paths = [Path(p) for p in sys.argv[1:]] or sorted(Path("approved").glob("*.json"))
    if not paths:
        raise ValueError("No models supplied")
    for path in paths:
        print(validate(path)["Id"], "format OK")
