# yt-discord-urlcheck

Scans a YouTube channel's video descriptions for Discord invite links
and reports which ones are broken, expired, and/or repeat across multiple videos.

## Requirements
- Python 3.6+

## How to use

This script expects a JSONL file where each line contains a JSON object with video 
metadata including `id` and `description` fields.

**To extract video data from a YouTube channel**, you may use yt-dlp:

```bash
pip install yt-dlp
yt-dlp --dump-json --skip-download "<channel\_url>" > videos\_raw.jsonl
```

Or any other tool that can provide such data to you.

## Example usage
```bash
python discordcheck.py videos_raw.jsonl
python discordcheck.py videos_raw.jsonl -o results.csv
```
