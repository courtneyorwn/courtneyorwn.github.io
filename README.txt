BENDY ON REPEAT — private source (keep this OUT of any public repo)

This folder holds the readable portfolio content and original images.
data.json on the website is built from it and encrypted with the access code.
If these files are public, anyone can read the case studies without the code.

  src/content.py   All text (EN/TH): projects, case studies, capabilities, about, contact, UI labels
  img/             Images used by the case studies (webp/jpg)
  build.py         Encrypts everything into data.json

To change content or the access code:
  1. Edit src/content.py (text) or add images to img/ and reference them by file name.
  2. To change the access code, edit CODE = "BDY001" in build.py.
     The site checks the code ignoring case and spaces.
  3. Run:  pip install cryptography
           python3 build.py
  4. Copy the new data.json next to index.html in the website repo and push.
