"""Archive my published portfolio media and make a local index of the originals."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
import re
from urllib.request import build_opener, HTTPRedirectHandler
import time

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "docs" / "media"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        raise ValueError("Not following an external location")


def download(item):
    name, url = item
    if not re.fullmatch(r"[a-z0-9-]+", name):
        raise ValueError("Invalid label")
    if not re.fullmatch(r"https://static\.wixstatic\.com/media/755c4f_[0-9a-f]+~mv2\.(png|jpg)",url):
        raise ValueError("Unrecognized source")
    path = DEST / (name + Path(url).suffix)
    if path.exists():
        return name, path.stat().st_size
    signature = b"\x89PNG\r\n\x1a\n" if path.suffix == ".png" else b"\xff\xd8\xff"
    for attempt in range(3):
        try:
            with build_opener(NoRedirect()).open(url,timeout=40) as response:
                body = response.read(42_000_001)
            if len(body) > 42_000_000 or not body.startswith(signature):
                raise ValueError("Unexpected image format or size")
            path.write_bytes(body)
            return name, len(body)
        except (ValueError, OSError) as error:
            print(name, attempt+1, type(error).__name__, str(error)[:80], flush=True)
            time.sleep(1 + 2*attempt)
    return name, 0


if __name__ == "__main__":
    DEST.mkdir(parents=True,exist_ok=True)
    photos=json.loads(Path(__file__).with_name("photos.json").read_text(encoding="utf-8"))
    with ThreadPoolExecutor(max_workers=4) as pool:
        counts=dict(pool.map(download,photos.items()))
    print(json.dumps(counts,indent=2))
    if not all(counts.values()):
        raise SystemExit("Missing images. Check sources and retry.")
