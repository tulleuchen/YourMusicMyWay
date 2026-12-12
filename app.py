import os, re, json
from urllib.parse import urlparse
import httpx
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI(title="YourMusicMyWay")
class Entry(BaseModel):
    value: str
    kind: str = "auto"
class Track(BaseModel):
    title: str
    artist: str = ""

@app.get("/")
def home():
    return FileResponse("index.html")

@app.post("/api/identify")
async def identify(entry: Entry):
    value = entry.value.strip()
    if not value:
        raise HTTPException(400, "Enter a music link or name.")
    u = urlparse(value)
    if u.hostname == "open.spotify.com" and u.scheme == "https":
        m = re.fullmatch(r"/(?:intl-[a-z-]+/)?(track|artist|album|playlist)/([A-Za-z0-9]+)/?", u.path)
        if not m:
            raise HTTPException(400, "Unsupported Spotify link.")
        kind, ident = m.groups()
        if entry.kind not in ("auto", kind):
            raise HTTPException(400, "Selected type conflicts with the Spotify link.")
        url = f"https://open.spotify.com/{kind}/{ident}"
        try:
            async with httpx.AsyncClient(timeout=15) as client:
                r = await client.get("https://open.spotify.com/oembed", params={"url":url})
                r.raise_for_status()
                data = r.json()
        except (httpx.HTTPError, ValueError):
            raise HTTPException(502, "Spotify preview is unavailable. Try entering the name manually.")
        return {"kind":kind,"title":data.get("title", ""),"image":data.get("thumbnail_url"),"source":url,
                "tracks":[],"partial":kind=="playlist"}
    if u.scheme or u.netloc:
        raise HTTPException(400, "Only Spotify URLs are supported initially.")
    if entry.kind not in ("track","artist","album","playlist"):
        raise HTTPException(400, "Please select the content type.")
    return {"kind":entry.kind,"title":value,"tracks":[],"partial":entry.kind=="playlist"}

@app.post("/api/match")
async def match(track: Track):
    # Official YouTube search is an optional fallback, not a verified recording match.
    key = os.getenv("YOUTUBE_API_KEY")
    query = f"{track.title} {track.artist}".strip()
    if not key:
        return {"candidates":[],"message":"Automatic YouTube search requires an optional API key. Use the search links below."}
    try:
        async with httpx.AsyncClient(timeout=15) as client:
            r = await client.get("https://www.googleapis.com/youtube/v3/search",params={
                "key":key,"part":"snippet","type":"video","q":query,"maxResults":5})
            r.raise_for_status()
            items=r.json().get("items",[])
        return {"candidates":[{"id":x["id"]["videoId"],"title":x["snippet"]["title"],
                    "channel":x["snippet"]["channelTitle"]} for x in items]}
    except (httpx.HTTPError, ValueError, KeyError):
        raise HTTPException(502,"YouTube search is temporarily unavailable.")
