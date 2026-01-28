# -*- coding: utf-8 -*-
# @Time    : 2026/1/28 11:20
# @Author  : zhaoxiangpeng
# @File    : css.py
import re
import logging
from lxml import etree
logger = logging.getLogger(__name__)
true = True
OFFSET_ALGORITHM = {
    'left': lambda c, o: c + o,
    'right': lambda c, o: c - o,
}
RESPONSE_BODY = {
    "success": true,
    "challenge_type": "CSS1_challenge",
    "page_data": [
        {
            "display_html": "<style>:root { --offset-0-1920: calc(min((2 * 3 * 5px), (2 * 3 * 5px))); --offset-1-6214: calc(((2 * 3 * 5px) * 2 / 2)); }</style><span title=\"position data\" data-calc=\"0x2 * 0x3 * 0x5\" style=\"position:relative;left:var(--offset-0-1920)\">9</span>7<span title=\"position data\" data-calc=\"\u4e8c * \u4e09 * \u4e94\" style=\"position:relative;right:var(--offset-1-6214)\">4</span>2",
            "has_offset": true
        },
        {
            "display_html": "<span data-index=\"1\">9</span>401",
            "has_offset": true
        },
        {
            "display_html": "<style>:root { --offset-0-4948: calc((3 * 3 * 5px) / 1 * 1); --offset-1-7761: calc((3 * 5px) * 1); --neg-2-3858: calc(-1 * var(--offset-1-7761)); --offset-3-5124: calc((3 * 5px) * 1); --neg-4-1825: calc(-1 * var(--offset-3-5124)); --offset-5-2897: calc(((3 * 5px) * 2 / 2)); }</style><span data-index=\"5\" data-calc=\"\u4e09 * \u4e09 * \u4e94\" style=\"position:relative;left:var(--offset-0-4948)\">0</span><span data-pos=\"24\" data-calc=\"\u4e09 * \u4e94\" style=\"position:relative;left:var(--neg-2-3858)\">9</span><span data-index=\"0\" data-calc=\"0x3 * 0x5\" style=\"position:relative;left:var(--neg-4-1825)\">7</span><span data-offset=\"-20\" data-calc=\"0b11 * 0b101\" style=\"position:relative;right:var(--offset-5-2897)\">5</span>",
            "has_offset": true
        },
        {
            "display_html": "<style>:root { --offset-0-2766: calc(((3 * 5px) * 2 / 2)); --offset-1-8941: calc((2 * 3 * 5px) - 0px + 0px); --offset-2-4415: calc(max((2 * 3 * 5px), (2 * 3 * 5px))); --neg-3-9979: calc(-1 * var(--offset-2-4415)); --offset-4-2231: calc((3 * 5px) * 1); }</style><span data-type=\"char\" data-calc=\"\u4e09 * \u4e94\" style=\"position:relative;left:var(--offset-0-2766)\">0</span><span data-pos=\"37\" data-calc=\"0b10 * 0b11 * 0b101\" style=\"position:relative;left:var(--offset-1-8941)\">4</span><span data-pos=\"2\" data-calc=\"0x2 * 0x3 * 0x5\" style=\"position:relative;left:var(--neg-3-9979)\">3</span><span data-type=\"char\" data-calc=\"0x3 * 0x5\" style=\"position:relative;right:var(--offset-4-2231)\">8</span>",
            "has_offset": true
        },
        {
            "display_html": "<style>:root { --offset-0-9950: calc(((2 * 3 * 5px) + 1px - 1px)); --offset-1-1996: calc((3 * 5px) - 0px + 0px); --neg-2-3036: calc(-1 * var(--offset-1-1996)); --offset-3-8674: calc(min((3 * 5px), (3 * 5px))); --neg-4-9556: calc(-1 * var(--offset-3-8674)); }</style><span data-type=\"char\">8</span><span data-index=\"4\" data-calc=\"0x2 * 0x3 * 0x5\" style=\"position:relative;left:var(--offset-0-9950)\">8</span><span data-type=\"char\" data-calc=\"0x3 * 0x5\" style=\"position:relative;left:var(--neg-2-3036)\">9</span><span data-index=\"2\" data-calc=\"\u4e09 * \u4e94\" style=\"position:relative;left:var(--neg-4-9556)\">6</span>",
            "has_offset": true
        },
        {
            "display_html": "<style>:root { --offset-0-8072: calc(((3 * 3 * 5px) + 1px - 1px)); --offset-1-2038: calc((3 * 5px) + 0px); --offset-2-1221: calc((2 * 3 * 5px) - 0px + 0px); --neg-3-4423: calc(-1 * var(--offset-2-1221)); --offset-4-6613: calc((2 * 3 * 5px) - 0px + 0px); }</style><span data-type=\"char\" data-calc=\"0x3 * 0x3 * 0x5\" style=\"position:relative;left:var(--offset-0-8072)\">5</span><span data-index=\"7\" data-calc=\"0x3 * 0x5\" style=\"position:relative;left:var(--offset-1-2038)\">8</span><span data-index=\"6\" data-calc=\"0b10 * 0b11 * 0b101\" style=\"position:relative;left:var(--neg-3-4423)\">1</span><span title=\"position data\" data-calc=\"\u4e8c * \u4e09 * \u4e94\" style=\"position:relative;right:var(--offset-4-6613)\">9</span>",
            "has_offset": true
        },
        {
            "display_html": "<style>:root { --offset-0-2936: calc((3 * 3 * 5px) * 1); --offset-1-4160: calc((3 * 5px) - 0px + 0px); --offset-2-9977: calc((2 * 3 * 5px) / 1 * 1); --offset-3-4895: calc(((2 * 3 * 5px) * 2 / 2)); --neg-4-7376: calc(-1 * var(--offset-3-4895)); }</style><span data-pos=\"100\" data-calc=\"c * c * e\" style=\"position:relative;left:var(--offset-0-2936)\">0</span><span title=\"position data\" data-calc=\"0b11 * 0b101\" style=\"position:relative;left:var(--offset-1-4160)\">2</span><span data-index=\"8\" data-calc=\"b * c * e\" style=\"position:relative;right:var(--offset-2-9977)\">3</span><span data-index=\"7\" data-calc=\"b * c * e\" style=\"position:relative;left:var(--neg-4-7376)\">8</span>",
            "has_offset": true
        },
        {
            "display_html": "<style>:root { --offset-0-1706: calc(((3 * 5px) + 1px - 1px)); --offset-1-1558: calc((3 * 5px) - 0px + 0px); --neg-2-6781: calc(-1 * var(--offset-1-1558)); --offset-3-9805: calc((3 * 5px) / 1 * 1); --offset-4-2163: calc(((3 * 5px) * 2 / 2)); }</style><span title=\"position data\" data-calc=\"0x3 * 0x5\" style=\"position:relative;left:var(--offset-0-1706)\">8</span><span data-index=\"6\" data-calc=\"0b11 * 0b101\" style=\"position:relative;left:var(--neg-2-6781)\">1</span><span data-pos=\"48\" data-calc=\"0x3 * 0x5\" style=\"position:relative;left:var(--offset-3-9805)\">1</span><span data-pos=\"51\" data-calc=\"c * e\" style=\"position:relative;right:var(--offset-4-2163)\">8</span>",
            "has_offset": true
        },
        {
            "display_html": "<style>:root { --offset-0-4139: calc(((3 * 5px) + 1px - 1px)); --offset-1-7139: calc(min((3 * 5px), (3 * 5px))); }</style><span data-type=\"char\" data-calc=\"c * e\" style=\"position:relative;left:var(--offset-0-4139)\">0</span><span data-index=\"1\" data-calc=\"0x3 * 0x5\" style=\"position:relative;right:var(--offset-1-7139)\">6</span>6<span title=\"position data\">5</span>",
            "has_offset": true
        },
        {
            "display_html": "<style>:root { --offset-0-8228: calc(max((3 * 5px), (3 * 5px))); --offset-1-5144: calc((3 * 5px) + 0px); }</style><span data-offset=\"14\">4</span><span data-index=\"0\" data-calc=\"0b11 * 0b101\" style=\"position:relative;left:var(--offset-0-8228)\">6</span><span data-type=\"char\" data-calc=\"0b11 * 0b101\" style=\"position:relative;right:var(--offset-1-5144)\">9</span>1",
            "has_offset": true
        }
    ],
    "current_page": 2,
    "total_pages": 100,
    "message": "\u6210\u529f\u83b7\u53d6\u7b2c2\u9875\u6570\u636e (CSS1_challenge)"
}


def calc_offset(style_list, ele_px: int = 15) -> dict:
    style_map = dict()
    for style in style_list:
        key, val_str = style.split(': ')
        val_str = val_str.strip(';')
        string = val_str[5:-1]
        if 'var' in string:
            # 取引用样式的声明
            ref_var = re.search(r'var\((.*?)\)', string).group(1)
            string = string.replace(f'var({ref_var})', f'{style_map[ref_var]}px')  # 从存储的地方取值
        string = string.replace('px', '')
        style_map[key] = eval(string)
    return {k: int(v/ele_px) for k, v in style_map.items()}


def parse_one(h) -> int:
    # 把style单独取出来
    if h.startswith('<style>'):
        style, tml = h[7:].split('</style>')
        r = re.search(r':root \{(.*?)\}', style).group(1)
        css = r.strip().split('; ')
        offset_map = calc_offset(css)
    else:
        tml = h
        offset_map = {}

    html = '<div>' + tml + '</div>'
    tree = etree.HTML(html)
    curr = 0
    raw = ['*'] * 4
    rs = ['*'] * 4
    for node in tree.xpath('//div/child::node()'):
        if isinstance(node, str):
            for t in list(node):
                curr += 1
                raw[curr - 1] = t
                rs[curr - 1] = t
            continue
        curr += 1
        node_style = node.xpath('./@style')
        node_text = node.xpath('./text()')
        if node_text and not node_style:
            # 补一个None当作没有style的情况
            node_style = [None] * len(node_text)
        for s, val in zip(node_style, node_text):
            raw[curr - 1] = val
            if s is None:
                # 没有样式就认为在当前的位置
                rs[curr-1] = val
                continue
            loc_f, loc = s.split(';')
            pitch, var_style = loc.split(':')
            style_id = var_style.replace('var(', '').replace(')', '')
            real_loc = OFFSET_ALGORITHM[pitch](curr,  offset_map[style_id])
            for t in list(val):
                rs[real_loc - 1] = t
    out = ''.join(rs)
    logger.debug(f'{raw} -> {out}')
    return int(out)


def calculate(body: dict):
    datas = body.get('page_data')
    nums = []
    for data in datas:
        has_offset: bool = data.get('has_offset')
        html = data.get('display_html').strip()
        X = parse_one(html)
        nums.append(int(X))
    sum_num = sum(nums)
    logger.info('%s -> %s' % (nums, sum_num))
    return sum_num


if __name__ == '__main__':
    calculate(RESPONSE_BODY)

