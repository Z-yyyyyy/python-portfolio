# -*- coding: utf-8 -*-
"""
批量压缩昆工校园照片并生成缩略图。

用法（在项目根目录下执行）：
    python scripts/make_thumbs.py

输入：
    assets/images/kungong/*.jpg          —— 25 张原图（竖幅 787×1400）
输出：
    assets/images/kungong/thumbs/*.jpg  —— 缩略图（宽 420，高度按比例，JPEG q80）

依赖：Pillow（pip install Pillow）
"""

from pathlib import Path
from PIL import Image
import sys

ROOT = Path(__file__).resolve().parent.parent
SRC  = ROOT / 'assets' / 'images' / 'kungong'
DST  = SRC / 'thumbs'
THUMB_W = 420
JPEG_Q  = 80


def main() -> int:
    DST.mkdir(parents=True, exist_ok=True)

    jpgs = sorted(SRC.glob('kg*.jpg'))
    if not jpgs:
        print(f'[make_thumbs] 未在 {SRC} 找到 kg*.jpg')
        return 1

    ok, skip = 0, 0
    for f in jpgs:
        out = DST / f.name
        if out.exists() and out.stat().st_mtime > f.stat().st_mtime:
            skip += 1
            continue
        with Image.open(f) as im:
            w, h = im.size
            new_h = int(h * THUMB_W / w)
            im.thumbnail((THUMB_W, new_h), Image.LANCZOS)
            im.save(out, 'JPEG', quality=JPEG_Q, optimize=True)
        print(f'[make_thumbs] {f.name:10s} {w}x{h}  ->  {THUMB_W}x{new_h}')
        ok += 1

    print(f'[make_thumbs] 完成：新生成 {ok} 张，跳过 {skip} 张已是最新')
    return 0


if __name__ == '__main__':
    sys.exit(main())
