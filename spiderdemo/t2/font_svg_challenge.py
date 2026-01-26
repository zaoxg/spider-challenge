# -*- coding: utf-8 -*-
# @Time    : 2025/12/12 14:40
# @Author  : zhaoxiangpeng
# @File    : font_svg_challenge.py

from PIL import Image
from io import BytesIO


def svg2img(body):
    img = Image.open(BytesIO(body.encode()))
    return img


def t_svg2img():
    with open('page1.svg', 'r') as f:
        svg_content = f.read()
        svg2img(svg_content)


if __name__ == '__main__':
    t_svg2img()
