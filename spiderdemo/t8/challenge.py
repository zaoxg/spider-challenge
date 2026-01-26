# -*- coding: utf-8 -*-
# @Time    : 2026/1/26 14:14
# @Author  : zhaoxiangpeng
# @File    : challenge.py
import time
import requests
from spiderdemo.userConfig import USER_HEADERS
from spiderdemo.log import logger


def main():
    all_sum = 0
    for i in range(1, 101):
        logger.info("当前第 %s 页" % i)
        resp = requests.get(
            'https://www.spiderdemo.cn/font_anti/api/font_anti_challenge/page/%(page)s/' % {"page": i},
            headers=USER_HEADERS,
            # cookies=userConfig.COOKIES,
            params={"challenge_type": "font_anti_challenge"},
        )
        resp_json = resp.json()
        one_page_sum = sum(resp_json.get('page_data'))
        all_sum += one_page_sum
        time.sleep(0.2)
    logger.info("最终结果: %s" % all_sum)
    return


if __name__ == '__main__':
    main()