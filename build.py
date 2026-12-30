import json, os, base64, sys
sys.path.insert(0, 'src'); import content as C
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
CODE = "BDY001"
used = set()
def walk(o):
    if isinstance(o, dict): [walk(v) for v in o.values()]
    elif isinstance(o, list): [walk(v) for v in o]
    elif isinstance(o, str) and (o.endswith('.webp') or o.endswith('.jpg')): used.add(o)
data = {"site": C.SITE, "caps": C.CAPS, "proj": C.PROJ, "cases": C.CASES, "ui": C.UI, "status": C.STATUS}
walk(data); used.add("portrait.jpg")
missing = [u for u in used if not os.path.exists('img/' + u)]
assert not missing, missing
data["img"] = {u: base64.b64encode(open('img/' + u, 'rb').read()).decode() for u in sorted(used)}
plain = json.dumps(data, ensure_ascii=False, separators=(',', ':')).encode()
salt, iv = os.urandom(16), os.urandom(12)
key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=310000).derive(CODE.encode())
open('data.json', 'w').write(json.dumps({'v': base64.b64encode(salt + iv + AESGCM(key).encrypt(iv, plain, None)).decode()}))
print(len(used), "images;", os.path.getsize('data.json') // 1024, "KB")
