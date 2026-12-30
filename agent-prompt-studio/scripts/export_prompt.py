"""Export one registered persona as a standalone system prompt."""

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNTIME_REFERENCES = ("examples.md", "02-contrast-pairs.md")


def read_text(path):
    text = path.read_text(encoding="utf-8").strip()
    if not text:
        raise ValueError(f"Empty file: {path}")
    return text


def load_catalog():
    catalog = json.loads(read_text(ROOT / "personas" / "catalog.json"))
    default = catalog["default"]
    by_id = {}
    names = {}
    for persona in catalog["personas"]:
        persona_id = persona["id"]
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", persona_id):
            raise ValueError(f"Invalid persona ID: {persona_id}")
        if persona_id in by_id:
            raise ValueError(f"Duplicate persona ID: {persona_id}")
        by_id[persona_id] = persona
        for name in [persona_id, persona["name"], *persona["aliases"]]:
            key = name.strip().casefold()
            if not key:
                raise ValueError(f"Empty persona name or alias: {persona_id}")
            if key in names and names[key] != persona_id:
                raise ValueError(f"Name or alias shared by two personas: {name}")
            names[key] = persona_id
        read_text(ROOT / "personas" / persona_id / "PROFILE.md")

    if default not in by_id:
        raise ValueError(f"Default persona is not registered: {default}")
    return default, by_id


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--persona", metavar="ID", help="Registered ID (uses catalog default if omitted)")
    args = parser.parse_args()

    try:
        default, by_id = load_catalog()
        persona_id = args.persona if args.persona is not None else default
        if persona_id not in by_id:
            parser.error(f"Unknown persona ID {persona_id!r}. Available IDs: {', '.join(by_id)}")

        profile_dir = ROOT / "personas" / persona_id
        name = by_id[persona_id]["name"]
        sections = [
            f"# Agent Prompt Studio · {name}\n\n"
            f"此文本已载入 {name}（`{persona_id}`）。将后续用户消息中明确指定的原话改写成下游 Agent 的提示词。"
            "区分改写要求和待处理材料。若用户要求切换人格，说明需载入目标人格的提示词。",
            read_text(ROOT / "references" / "rewrite-rules.md"),
            read_text(profile_dir / "PROFILE.md"),
        ]
        for filename in RUNTIME_REFERENCES:
            path = profile_dir / "references" / filename
            if path.exists():
                sections.append(read_text(path))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        parser.error(f"Cannot export prompt: {error}")

    print("\n\n---\n\n".join(sections))


if __name__ == "__main__":
    main()
