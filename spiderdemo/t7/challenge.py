import time
import requests
from spiderdemo.userConfig import USER_HEADERS
from spiderdemo.t7.css import calculate
from spiderdemo.log import logger


def main():
    all_sum = 0
    for i in range(1, 101):
        logger.info("当前第 %s 页" % i)
        resp = requests.get(
            'https://www.spiderdemo.cn/css_anti/api/CSS1_challenge/page/%(page)s/' % {"page": i},
            headers=USER_HEADERS,
            # cookies=userConfig.COOKIES,
            params={"challenge_type": "CSS1_challenge"},
        )
        resp_json = resp.json()
        one_page_sum = calculate(resp_json)
        all_sum += one_page_sum
        time.sleep(0.2)
    logger.info("最终结果: %s" % all_sum)
    return


if __name__ == '__main__':
    main()
