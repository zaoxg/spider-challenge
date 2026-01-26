# -*- coding: utf-8 -*-
# @Time    : 2026/1/26 13:34
# @Author  : zhaoxiangpeng
# @File    : t1.py
import logging
import time
import httpx
import requests
from spiderdemo import userConfig
from spiderdemo.log import logger

session = requests.Session()
headers = {
  'accept': 'application/json, text/javascript, */*; q=0.01',
  'accept-language': 'zh-CN,zh;q=0.9',
  'priority': 'u=1, i',
  'referer': 'https://www.spiderdemo.cn/sec1/header_check/',
  'sec-ch-ua': '"Not;A=Brand";v="99", "Google Chrome";v="139", "Chromium";v="139"',
  'sec-ch-ua-mobile': '?0',
  'sec-ch-ua-platform': '"Windows"',
  'sec-fetch-dest': 'empty',
  'sec-fetch-mode': 'cors',
  'sec-fetch-site': 'same-origin',
  'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36',
  'x-requested-with': 'XMLHttpRequest',
  'Cookie': 'sessionid=n3v7tgdxuj3rc4lufeycy10mgli324hy; csrftoken=MjyzMuCQrAmw5dvgrwXz8EhYvNl4sw5C'
}

def main():
    all_sum = 0
    for i in range(1, 101):
        logger.info("当前第 %s 页" % i)
        resp = httpx.get(
            'https://www.spiderdemo.cn/sec1/api/challenge/page/%(page)s/' % {"page": i},
            headers=headers,
            # cookies=userConfig.COOKIES,
            params={"challenge_type": "header_check"},
        )
        resp_json = resp.json()
        one_page_sum = sum(resp_json.get('page_data'))
        all_sum += one_page_sum
        time.sleep(0.2)
    logger.info("最终结果: %s" % all_sum)
    return


if __name__ == '__main__':
    main()