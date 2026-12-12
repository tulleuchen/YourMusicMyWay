# YourMusicMyWay

Account-free music discovery prototype. Spotify links are identified using public oEmbed metadata; playback is delegated to YouTube.

## Run in GitHub Codespaces
Upload the contents of this directory to a repository. Create a Codespace on the main branch. In its terminal run:

```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

Open forwarded port 8000. Locally, install `pip install -r requirements.txt` first.

## Current capabilities and limits
- Spotify track, artist, album and playlist URL detection; manual text with type selection.
- Public Spotify oEmbed title and artwork (network access required).
- YouTube Music and YouTube search links, no account or API key needed.
- Playlist preview artwork and manual track transcription. No automatic OCR or full playlist retrieval yet.
- Optional `YOUTUBE_API_KEY` environment variable enables official YouTube video search candidates. Select a recording before playback. Never commit the key; use Codespaces secrets.
- YouTube IFrame player with play/pause, next resolved track and external playback link. Embedding may be prohibited; actual playback depends on YouTube and browser settings.
- Automatic YouTube Music matching and automatic fallback from that service are not implemented yet. The search links are manual.
- No shareable conversion persistence, authentication, or production hosting yet.

## Regression example
https://open.spotify.com/playlist/37i9dQZEVXgLPYpOhjmqBl

Visible preview transcription (third artist uncertain):
```
Miss Misery | Elliott Smith
Stupidity Tries | Elliott Smith
Low |
Strung Out Again | Elliott Smith
```

## Next milestones
1. Test live oEmbed for each content type.
2. Investigate permitted automatic metadata extraction and preview image recognition.
3. Implement YouTube Music candidate search using a permitted provider, then YouTube fallback.
4. Improve matching confidence and ambiguous results.
5. Test embedded playback and external fallback in Codespaces.
6. Review provider terms, quotas, privacy and branding before public deployment.
