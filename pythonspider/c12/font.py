# -*- coding: utf-8 -*-
# @Time    : 2026/1/27 11:04
# @Author  : zhaoxiangpeng
# @File    : font.py
import io
import base64
import logging
from fontTools.ttLib import TTFont
logger = logging.getLogger(__name__)
RESPONSE_BODY = {
    "status": "1",
    "state": "success",
    "data": [
        {
            "value": "&#xf375 &#xe449 &#xe449 &#xe449 "
        },
        {
            "value": "&#xee4a &#xf712 &#xf80c &#xee4a "
        },
        {
            "value": "&#xe449 &#xf12f &#xee4a &#xf295 "
        },
        {
            "value": "&#xe44d &#xe458 &#xee4a "
        },
        {
            "value": "&#xe458 &#xe44d &#xee4a &#xf0d6 "
        },
        {
            "value": "&#xe449 &#xe44d &#xf295 &#xe449 "
        },
        {
            "value": "&#xf80c &#xe458 &#xe44d &#xee4a "
        },
        {
            "value": "&#xf375 &#xf295 &#xe44d &#xe458 "
        },
        {
            "value": "&#xf375 &#xe449 &#xf0d6 &#xf80c "
        },
        {
            "value": "&#xe458 &#xf0d6 &#xe458 &#xe458 "
        }
    ]
}


def read_font():
    font = TTFont("aiding.woff")
    return font


def b642font(b64_data: str):
    font = TTFont(io.BytesIO(base64.b64decode(b64_data)))

    return font


def calculate(body: dict, font: TTFont = None):
    font_mp = {}
    if not font:
        font = read_font()
    font_mp = font.getBestCmap()

    def get_one(char: str):
        # 字符转16进制
        s = char.replace('&#', '0')
        return int(s, 16)

    def get_glyph(num: int) -> str:
        font_n = font_mp.get(num)  # 通过码获取到字形name
        font_v = font.getGlyphID(font_n)
        if font_v == 10:
            font_v = 0
        return font_v.__str__()

    datas = body.get('data')
    nums = []
    for data in datas:
        value = data.get('value').strip()
        group = [get_one(char) for char in value.split(' ')]
        X = ''.join([get_glyph(num) for num in group])
        nums.append(int(X))
    sum_num = sum(nums)
    logger.debug('%s -> %s' % (nums, sum_num))
    return sum_num


if __name__ == '__main__':
    # f = read_font()
    # print(f)
    print(calculate(RESPONSE_BODY))


