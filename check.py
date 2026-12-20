"""Check language sources offline. The host verifies the publisher signature."""

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "plugins"
SOURCE = ROOT / "languages"
TOKEN = re.compile(r"\{[0-9]\}")
FORBIDDEN = re.compile(r'[{}<>&"|\x00-\x1f\x7f-\x9f\u061c\u200e\u200f\u2028-\u202e\u2066-\u2069]')


def unique(pairs):
    data = dict(pairs)
    if len(pairs) != len(data):
        raise ValueError("Duplicate JSON key")
    return data


def read(path):
    return json.loads(path.read_bytes(), object_pairs_hook=unique)


def check(published):
    manifest = read(SOURCE / "manifest.json")
    manifest.pop("$schema", None)
    if manifest["id"] != "photomind.languages" or manifest["api"] != 2:
        raise ValueError("Unexpected plugin identity")
    if manifest.keys() != {"api", "id", "name", "version", "description", "languages"}:
        raise ValueError("Expected a language-only manifest")
    files = {file.stem: file for file in (SOURCE / "languages").glob("*.json")}
    if sorted(manifest["languages"]) != sorted(files) or not files:
        raise ValueError("Declared languages and catalogs must match")
    translations = {}
    for tag, file in files.items():
        table = read(file)
        if not isinstance(table, dict) or not 1 <= len(table) <= 4096:
            raise ValueError(f"Invalid {tag} dictionary")
        for key, value in table.items():
            for text in (key, value):
                if (
                    not isinstance(text, str)
                    or not text.strip()
                    or len(text.encode("utf-16-le")) > 4096
                    or FORBIDDEN.search(TOKEN.sub("", text))
                ):
                    raise ValueError(f"Invalid text at {tag} {key!r}")
            if sorted(TOKEN.findall(key)) != sorted(TOKEN.findall(value)):
                raise ValueError(f"Placeholders differ at {tag} {key!r}")
        if translations and next(iter(translations.values())).keys() != table.keys():
            raise ValueError(f"Message keys differ in {tag}")
        translations[tag] = table
        print(tag, len(table))
    payload = {"manifest": manifest, "translations": translations}
    if published:
        file = ROOT / "photomind.languages.pmpack"
        obj = read(file)
        if (
            file.stat().st_size > 256 * 1024
            or not obj.get("signature")
            or obj["package"] != payload
        ):
            raise ValueError("Published package and repository sources differ")
        print("Release payload matches source.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--published", action="store_true", help="also compare the release file")
    check(parser.parse_args().published)
