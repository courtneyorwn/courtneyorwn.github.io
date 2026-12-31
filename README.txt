BENDY ON REPEAT — website files

index.html   The whole site (design, code, password screen).
data.json    All portfolio content and images, encrypted with the access code.

To put it online, upload both files together to any static host
(Cloudflare Pages, Netlify, Vercel or GitHub Pages). Keep them in the same folder.

The site loads React from cdnjs.cloudflare.com and the Thai font from Google Fonts,
so it needs an internet connection to run. It will not work by double-clicking
index.html on your computer, because browsers block loading data.json from a file.
To preview locally, run a small web server in this folder, for example:
  python3 -m http.server 8000
then open http://localhost:8000

Changing the access code means re-encrypting data.json. Ask Claude to rebuild it.
