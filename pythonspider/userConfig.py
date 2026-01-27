# -*- coding: utf-8 -*-
# @Time    : 2025/12/12 14:31
# @Author  : zhaoxiangpeng
# @File    : userConfig.py

COOKIES_STRING = 'sessionid=a0yh0px9xa7tb402ak6pgi1hany5wgg4'
COOKIES = {s.split('=')[0]: s.split('=')[1] for s in COOKIES_STRING.split(';')}

USER_HEADERS = {
  'accept': 'application/json, text/javascript, */*; q=0.01',
  'accept-language': 'zh-CN,zh;q=0.9',
  'cache-control': 'no-cache',
  'content-type': 'application/x-www-form-urlencoded; charset=UTF-8',
  'origin': 'https://www.python-spider.com',
  'pragma': 'no-cache',
  'priority': 'u=1, i',
  # 'referer': 'https://www.python-spider.com/challenge/12',
  'sec-ch-ua': '"Not;A=Brand";v="99", "Google Chrome";v="139", "Chromium";v="139"',
  'sec-ch-ua-mobile': '?0',
  'sec-ch-ua-platform': '"Windows"',
  'sec-fetch-dest': 'empty',
  'sec-fetch-mode': 'cors',
  'sec-fetch-site': 'same-origin',
  'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36',
  'x-requested-with': 'XMLHttpRequest',
  'Cookie': COOKIES_STRING
}
USER = 'cHVibGljV3l0L2ZYaXFIQkg4QXg4cFBEVm5iWGg5Ly8vLy8v'
USERNAME = 'zhaopp'
EMAIL = '1943364377@qq.com'
PASSWORD = 'zzz123456'

