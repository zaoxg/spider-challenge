# -*- coding: utf-8 -*-
# @Time    : 2026/1/27 13:07
# @Author  : zhaoxiangpeng
# @File    : challenge.py

import time

import requests
from pythonspider.c12.font import calculate
from pythonspider.log import logger
from pythonspider.userConfig import USER_HEADERS

session = requests.Session()


def main():
    all_sum = 0
    for i in range(1, 101):
        logger.info("当前第 %s 页" % i)
        resp = session.post(
            'https://www.python-spider.com/api/challenge12',
            headers=USER_HEADERS,
            data={"page": i},
        )
        one_page_sum = calculate(resp.json())
        all_sum += one_page_sum
        time.sleep(0.2)
    logger.info("最终结果: %s" % all_sum)
    return


if __name__ == '__main__':
    main()
