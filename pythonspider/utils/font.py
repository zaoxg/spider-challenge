# -*- coding: utf-8 -*-
# @Time    : 2026/1/27 13:40
# @Author  : zhaoxiangpeng
# @File    : font.py
import io
import base64
from fontTools.ttLib import TTFont


def b642font(b64_data: str):
    font = TTFont(io.BytesIO(base64.b64decode(b64_data)))

    return font


def read_font(file):
    font = TTFont(file)
    return font


if __name__ == '__main__':
    f = read_font('../c13/font.ttf')
    print(f)
