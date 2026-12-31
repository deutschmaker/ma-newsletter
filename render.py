import json
import sys
from pathlib import Path
from urllib.parse import quote

from validate import validate_digest


def markdown_text(value: str) -> str:
    for character in "\\`*_{}[]()#+-.!|>":
        value = value.replace(character, f"\\{character}")
    return value


def source_link(url: str) -> str:
    safe_url = quote(url, safe=":/?#@!$&'*+,;=%-._~")
    if url.startswith(("http://", "https://")):
        return f"[Source]({safe_url})"
    return f"Source: `{url}`"


def render_records(title: str, records: list[dict]) -> list[str]:
    lines = [f"## {title}", ""]
    if not records:
        return lines + ["_None._", ""]

    for record in records:
        company = markdown_text(record["company"])
        ebitda = record.get("ebitda_estimate_usd")
        ebitda_text = "Not reported" if ebitda is None else f"${ebitda:,.0f}"
        confidence = f"{record['confidence']:.0%}"
        verified = "Yes" if record["ebitda_verified"] else "No"
        lines.extend(
            [
                f"### {company}",
                f"- Region: {markdown_text(record['region'])}",
                f"- EBITDA estimate (USD): {ebitda_text}",
                f"- EBITDA verified: {verified}",
                f"- Confidence: {confidence}",
                f"- {source_link(record['source_url'])}",
                "",
            ]
        )
    return lines


def render_digest(digest: dict) -> str:
    lines = [f"# Mid-Atlantic M&A Digest: {digest['run_date']}", ""]
    lines.extend(render_records("Confirmed Deals", digest["confirmed_deals"]))
    lines.extend(render_records("Sourcing Candidates", digest["sourcing_candidates"]))

    lines.extend(["## Quarantined Items", ""])
    if digest["quarantined_items"]:
        for item in digest["quarantined_items"]:
            lines.append(f"- {source_link(item['source_url'])}: {markdown_text(item['reason'])}")
        lines.append("")
    else:
        lines.extend(["_None._", ""])

    return "\n".join(lines)


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 render.py generated/digests/YYYY-MM-DD.json")
        return 1

    digest_path = Path(sys.argv[1])
    if validate_digest(digest_path) != 0:
        return 1

    digest = json.loads(digest_path.read_text(encoding="utf-8"))
    markdown_path = digest_path.with_suffix(".md")
    markdown_path.write_text(render_digest(digest), encoding="utf-8")
    print(f"Rendered: {markdown_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())