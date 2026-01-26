# -*- coding: utf-8 -*-
# @Time    : 2025/12/12 11:29
# @Author  : zhaoxiangpeng
# @File    : challenge.py
import logging
import time

import requests
from spiderdemo.t9.spiderdemo_font_anti_font_sprites_challenge import calculate
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

session = requests.Session()
headers = {
  'accept': 'application/json, text/javascript, */*; q=0.01',
  'accept-language': 'zh-CN,zh;q=0.9',
  'referer': 'https://www.spiderdemo.cn/font_anti/font_sprites_challenge/?challenge_type=font_sprites_challenge',
  'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36',
  'Cookie': 'sessionid=gfzxswitp6ou2v7s0q62ernstpeawjya'
}


def main():
    all_sum = 0
    for i in range(1, 101):
        logger.info("当前第 %s 页" % i)
        resp = session.get(
            'https://www.spiderdemo.cn/font_anti/api/font_sprites_challenge/page/%(page)s/' % {"page": i},
            headers=headers,
            params={"challenge_type": "font_sprites_challenge"},
        )
        one_page_sum = calculate(resp.json())
        all_sum += one_page_sum
        time.sleep(1)
    logger.info("最终结果: %s" % all_sum)
    return


if __name__ == '__main__':
    main()

