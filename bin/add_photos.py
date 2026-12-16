#!/usr/bin/env python3
"""把 photo_inbox/ 裡的照片加進相簿。

用法：把照片放進 photo_inbox/相簿名稱/，執行 python3 bin/add_photos.py
直接放在 photo_inbox/ 的照片歸到「隨手拍」。
會縮圖、移除拍攝位置等資訊、寫入 _data/photos.yml，原檔移到 photo_inbox/done/。
需要 Pillow（pip install pillow）；HEIC 用 macOS 內建的 sips 轉檔。
"""
import datetime
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import tempfile

from PIL import Image, ImageOps

ROOT = pathlib.Path(__file__).resolve().parent.parent
INBOX = ROOT / "photo_inbox"
OUT = ROOT / "assets" / "photos"
DATA = ROOT / "_data" / "photos.yml"
ALBUMS = ROOT / "_albums"
DEFAULT_ALBUM = "隨手拍"
TYPES = {".jpg", ".jpeg", ".png", ".heic", ".webp"}


def open_image(path, tmp):
    if path.suffix.lower() == ".heic":
        converted = pathlib.Path(tmp) / (path.stem + ".jpg")
        subprocess.run(["sips", "-s", "format", "jpeg", str(path), "--out", str(converted)],
                       check=True, capture_output=True)
        path = converted
    return Image.open(path)


def taken_date(img, path):
    exif = img.getexif()
    raw = exif.get_ifd(0x8769).get(36867) or exif.get(306)
    try:
        return datetime.datetime.strptime(raw, "%Y:%m:%d %H:%M:%S").date()
    except (TypeError, ValueError):
        return datetime.date.fromtimestamp(path.stat().st_mtime)


def save(img, size, dest):
    copy = img.copy()
    copy.thumbnail((size, size))
    copy.info.pop("exif", None)
    copy.info.pop("xmp", None)
    copy.save(dest, "JPEG", quality=85)


def slugify(title):
    return re.sub(r"[^\w]+", "-", title).strip("-").lower() or "album"


def ensure_album(title, date):
    slug = slugify(title)
    page = ALBUMS / f"{slug}.md"
    if not page.exists():
        ALBUMS.mkdir(exist_ok=True)
        page.write_text(f"---\ntitle: {json.dumps(title, ensure_ascii=False)}\ndate: {date}\n---\n",
                        encoding="utf-8")
        print(f"新相簿：{title} → _albums/{slug}.md")
    return slug


def inbox_photos():
    """回傳 (檔案, 相簿名稱)。photo_inbox/done/ 是處理過的，不再掃。"""
    found = []
    for entry in sorted(INBOX.iterdir()):
        if entry.is_file():
            found.append((entry, DEFAULT_ALBUM))
        elif entry.name != "done":
            found += [(p, entry.name) for p in sorted(entry.iterdir()) if p.is_file()]
    return [(p, a) for p, a in found if p.suffix.lower() in TYPES and not p.name.startswith(".")]


def main():
    INBOX.mkdir(exist_ok=True)
    files = inbox_photos()
    if not files:
        print("photo_inbox/ 裡沒有照片")
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    failed = 0
    for path, album in files:
        try:
            digest = hashlib.sha1(path.read_bytes()).hexdigest()[:8]
            with tempfile.TemporaryDirectory() as tmp, open_image(path, tmp) as original:
                date = taken_date(original, path)
                name = f"{date}-{digest}"
                if (OUT / f"{name}.jpg").exists():
                    print(f"略過（已在相簿）：{path.name}")
                else:
                    img = ImageOps.exif_transpose(original).convert("RGB")
                    save(img, 1600, OUT / f"{name}.jpg")
                    save(img, 600, OUT / f"{name}-thumb.jpg")
                    slug = ensure_album(album, date)
                    with DATA.open("a", encoding="utf-8") as f:
                        f.write(f'\n- image: /assets/photos/{name}.jpg\n'
                                f'  thumb: /assets/photos/{name}-thumb.jpg\n'
                                f'  date: {json.dumps(str(date))}\n'
                                f'  album: {json.dumps(slug, ensure_ascii=False)}\n'
                                f'  caption: ""\n  place: ""\n  tags: []\n')
                    print(f"加入：{path.name} → {name}.jpg")
            done = INBOX / "done" / album
            done.mkdir(parents=True, exist_ok=True)
            path.rename(done / f"{digest}-{path.name}")
        except Exception as e:
            failed += 1
            print(f"失敗：{path.name}（{e}）", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
