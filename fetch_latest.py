"""Write latest.json from the channel's public YouTube RSS feed (run daily by GitHub Actions)."""
import json, re, urllib.request, xml.etree.ElementTree as ET

FEED = "https://www.youtube.com/feeds/videos.xml?channel_id=UCtir422oAKYpvXyFPSHQoRA"
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}
DATE_ONLY = re.compile(r"^\d{1,2} \w+ \d{4}$")

root = ET.fromstring(urllib.request.urlopen(FEED, timeout=30).read())
videos = []
for e in root.findall("a:entry", NS):
    title = re.sub(r"\s*#\w+", "", e.find("a:title", NS).text.split("\n")[0]).strip()
    if not title or DATE_ONLY.match(title):
        continue
    videos.append({"id": e.find("yt:videoId", NS).text,
                   "title": title,
                   "date": e.find("a:published", NS).text[:10]})

with open("latest.json", "w", encoding="utf-8") as f:
    json.dump(videos[:9], f, ensure_ascii=False, indent=1)
print(f"latest.json: {len(videos[:9])} videos")
