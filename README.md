# GlassGen — Glassmorphism CSS Generator  (Reel #6)

Tweak **blur, opacity, radius and border**, pick a theme, watch the glass card update live, then press **COPY CSS**.
Pure HTML + CSS + JavaScript — **no libraries**, mobile-first (390×844 layout). This repo also has the code that turns the tool into a cinematic 1080×1920 Instagram Reel (30 s, 30 fps, no voiceover).

हिंदी सार: `project/` में असली working tool है, `video/` में reel renderer, `assets/cover/` में cover और `docs/` में GitHub details।

## Features
- Live preview over animated colour orbs (so the blur is actually visible)
- 4 sliders: blur, opacity, radius, border
- 3 themes: Aurora, Sunset, Ocean
- Live, syntax-coloured CSS output (5 declarations)
- One-click copy (Clipboard API; works on `localhost` and `https`)

## Use it
Open `project/index.html` in a browser (or `cd project && python3 -m http.server 8000`).
The generated CSS:
```css
background: rgba(255,255,255,0.18);
backdrop-filter: blur(16px) saturate(140%);
border: 1px solid rgba(255,255,255,0.35);
border-radius: 24px;
box-shadow: 0 8px 32px rgba(0,0,0,.25);
```
Tip: add `-webkit-backdrop-filter` too if you need older Safari support.

## Folder structure
```
reel6-glassgen-css-generator/
├─ project/                 index.html  style.css  app.js
├─ video/                   reel.html  render.py  make_music.py  make_cover.py
├─ docs/                    GITHUB_REPO.md  REEL_FORMULA.md
├─ scripts/build_reel.sh    one-command build
├─ assets/                  cover/  screenshots/  audio/  demo/
├─ LICENSE  index.html (GitHub Pages redirect)  package.json  requirements.txt  .gitignore  content_history.json
```

## Requirements
Python 3.10+, ffmpeg, Chromium via Playwright. Node.js is optional (only for `npm run ...` shortcuts).
```bash
pip install -r requirements.txt
python3 -m playwright install chromium
```

## Build the reel
```bash
bash scripts/build_reel.sh        # or: npm run all
```
Step by step:
```bash
rm -rf video/frames               # never reuse stale frames
python3 -m http.server 8770 &     # keep running, from the project root
python3 video/render.py 0 900     # frames (resumable)
cd video && python3 make_music.py
ffmpeg -framerate 30 -i frames/f%05d.jpg -i music.wav -c:v libx264 -crf 18 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -shortest -movflags +faststart glassgen_reel6.mp4
cd .. && python3 video/make_cover.py
```

## GitHub
Repo name, description, README/.gitignore/License settings, commit message and push commands: `docs/GITHUB_REPO.md`.

## Troubleshooting
Black frames → server must run on port **8770** from the project root. Changed the scene? Delete `video/frames/` first.

License: MIT.
