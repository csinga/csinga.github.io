"""Check local routes and static assets on a built site."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import sys
import json

root = Path(__file__).resolve().parents[1]
folder = root/"docs"
files = {p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()}
if len(sys.argv) > 1:
    files.update(json.loads(Path(sys.argv[1]).read_text()))
links = []
ids = {}
class Check(HTMLParser):
    def handle_starttag(self,tag,attrs):
        row = dict(attrs)
        if tag == "img":
            assert "alt" in row, (page,tag)
        if "id" in row:
            assert row["id"] not in ids[page], (page,row["id"])
            ids[page].add(row["id"])
        for k in ("href","src","poster"):
            if k in row:
                dest=urlsplit(row[k])
                if dest.scheme or dest.netloc:
                    assert dest.scheme in {"https","mailto","tel"}
                else:
                    links.append((page,dest.path,dest.fragment))

for page in sorted(files):
    if page.endswith(".html"):
        ids[page]=set()
        Check().feed((folder/page).read_text(encoding="utf-8"))
for page,path,fragment in links:
    target=path.lstrip("/") if path else page
    if path.endswith("/"):
        target+="index.html"
    assert target in files, (page,target)
    if fragment:
        assert fragment in ids[target], (page,target,fragment)
print(f"Verified {len(links)} internal links across {len(ids)} pages.")
