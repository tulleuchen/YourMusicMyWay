# YourMusicMyWay

A static music discovery site. Open index.html or run `python -m http.server 8000` in Codespaces and open port 8000. No backend or keys are required.

Paste a Spotify link or enter a name and choose its type. Browser access to Spotify oEmbed may fail because of network or cross-origin restrictions. In that case open the source link and enter the title or tracks manually. Playlists require manual transcription.

Use Find song or Find all to reveal YouTube Music and YouTube searches. Paste a chosen recording's watch link to enable embedded playback and automatic advancement to the next selected recording. Some videos disallow embedding. The static site does not perform API-key-based candidate searches.

## GitHub Actions

Branch pushes and PRs to main run Chromium smoke tests using simulated provider responses. Download the static preview artifact from the run and extract it before opening index.html. Artifacts are public to signed-in repository readers. There is no hosted /dev/ route or password in this build.

Select GitHub Actions as the source in Settings → Pages before merging. Only successful pushes to main publish the site. The artifact includes only index.html and music.js.

## Regression example
https://open.spotify.com/playlist/37i9dQZEVXgLPYpOhjmqBl

Visible preview transcription (third artist uncertain):
```
Miss Misery | Elliott Smith
Stupidity Tries | Elliott Smith
Low |
Strung Out Again | Elliott Smith
```

