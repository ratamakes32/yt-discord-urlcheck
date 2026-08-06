#!/usr/bin/env python3
import re, json, argparse, csv

DISCORD_RE = re.compile(r"\bdiscord\b", re.I)
LINK_RE = re.compile(
    r"(?:https?://)?(?:www\.)?(?:discord(?:app)?\.com/invite/[A-Za-z0-9\-]+"
    r"|discord\.gg/[A-Za-z0-9\-]+"
    r"|discord\.com/channels/\d+/\d+/\d+)",
    re.I,
)

def normalize(s):
    s = s.strip()
    if not s:
        return s
    if not re.match(r"^https?://", s, re.I):
        s = "https://" + s.lstrip("/")
    return s.rstrip("/")

def scan(path):
    link_map = {}
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            obj = json.loads(line)
            vid = obj.get("id") or obj.get("webpage_url_metadata", {}).get("id")
            desc = obj.get("description") or obj.get("fulltitle") or ""
            for l in desc.splitlines():
                if DISCORD_RE.search(l):
                    links = LINK_RE.findall(l)
                    for n in ([normalize(x) for x in links] or [l.strip()]):
                        link_map.setdefault(n, set()).add(vid)
    return link_map

def main():
    p = argparse.ArgumentParser(description="Find repeated Discord links across a channel's video descriptions.")
    p.add_argument("input", help="Path to videos_raw.jsonl")
    p.add_argument("-o", "--output", help="Write results to CSV instead of stdout")
    args = p.parse_args()

    link_map = scan(args.input)
    ranked = sorted(link_map.items(), key=lambda kv: -len(kv[1]))

    if args.output:
        with open(args.output, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["link", "video_count", "video_ids"])
            for k, vids in ranked:
                w.writerow([k, len(vids), ";".join(sorted(vids))])
        print(f"Wrote {len(link_map)} entries to {args.output}")
    else:
        print("Unique discord lines/links:", len(link_map))
        for k, vids in ranked:
            print(f"\n{k}\nFound in: {', '.join(sorted(vids))}")

if __name__ == "__main__":
    main()
