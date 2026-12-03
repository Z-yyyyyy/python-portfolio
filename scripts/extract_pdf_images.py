# -*- coding: utf-8 -*-
"""
从昆工 PDF 画册（《昆工的美》）里批量提取内嵌图片。

用法：
    python scripts/extract_pdf_images.py "路径/昆工的美.pdf" "assets/images/kungong"

依赖：PyMuPDF（pip install pymupdf）

说明：
    原 PDF 画册我没入库，输出目录已放入 gitignore。
    这段脚本就是当初生成 25 张 kg01.jpg ~ kg25.jpg 的原始逻辑。
    接手者如果想复现（比如换一本 PDF），照着改参数即可。
"""

from pathlib import Path
import sys

try:
    import fitz  # PyMuPDF
except ImportError:
    print('[extract_pdf_images] 缺少依赖，请先 pip install pymupdf')
    sys.exit(1)


def main(pdf_path: str, out_dir: str) -> int:
    pdf = Path(pdf_path)
    out = Path(out_dir)
    if not pdf.exists():
        print(f'[extract_pdf_images] PDF 不存在：{pdf}')
        return 1

    out.mkdir(parents=True, exist_ok=True)

    doc = fitz.open(pdf)
    count = 0
    for page_no, page in enumerate(doc):
        for img_idx, img in enumerate(page.get_images(full=True)):
            xref = img[0]
            base_image = doc.extract_image(xref)
            ext = base_image['ext']
            if ext != 'jpeg':
                continue
            count += 1
            dst = out / f'kg{count:02d}.{ext}'
            dst.write_bytes(base_image['image'])
            print(f'[extract_pdf_images] kg{count:02d}.{ext}  page={page_no + 1}')

    doc.close()
    print(f'[extract_pdf_images] 共提取 {count} 张图片到 {out}')
    return 0


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print(__doc__)
        print('用法：python extract_pdf_images.py <PDF_PATH> <OUT_DIR>')
        sys.exit(2)
    sys.exit(main(sys.argv[1], sys.argv[2]))
