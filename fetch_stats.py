import json
import time
from datetime import datetime, timezone
import yt_dlp

def fetch_tiktok_stats():
    with open("urls.txt", "r", encoding="utf-8") as f:
        urls = [line.strip() for line in f if line.strip() and not line.startswith("#")]

    ydl_opts = {
        "quiet": True,
        "no_warnings": True,
        "skip_download": True,
        "extract_flat": False,
    }

    videos = []
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        for url in urls:
            try:
                info = ydl.extract_info(url, download=False)
                videos.append({
                    "account": info.get("uploader") or info.get("creator") or "Unknown",
                    "title": (info.get("title") or info.get("description") or "Untitled")[:60],
                    "url": url,
                    "views": info.get("view_count") or 0,
                    "likes": info.get("like_count") or 0,
                    "comments": info.get("comment_count") or 0,
                    "shares": info.get("repost_count") or 0,
                    "saves": info.get("save_count") or info.get("bookmark_count") or 0,
                })
                # Short pause to reduce rate-limiting risk
                time.sleep(2)
            except Exception as e:
                print(f"Failed to fetch {url}: {e}")

    output = {
        "last_updated": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "videos": videos
    }

    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)

if __name__ == "__main__":
    fetch_tiktok_stats()
