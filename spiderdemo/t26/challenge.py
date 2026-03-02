import time
import requests
from spiderdemo.userConfig import USER_HEADERS
# from spiderdemo.t26.proto import calculate, serialize
from spiderdemo.log import logger


def captcha():
    get_captcha_resp = requests.get(
        "https://www.spiderdemo.cn/captcha/api/click_stitch_challenge/captcha",
    )
    captcha_j = get_captcha_resp.json()
    if captcha_j['success']:
        captchaId = captcha_j['data']['captchaId']
        bg = captcha_j['data']['bg']
    verify_resp = requests.post(
        "https://www.spiderdemo.cn/captcha/api/click_stitch_challenge/verify"
    )


def main():
    all_sum = 0
    headers = USER_HEADERS
    headers['content-type'] = 'application/x-protobuf'
    for i in range(1, 101):
        logger.info("当前第 %s 页" % i)
        timestamp = int(time.time() * 1000)
        post_data = dict(
            page=i,
            timestamp=timestamp,
        )
        resp = requests.post(
            'https://www.spiderdemo.cn/authentication/api/protobuf_challenge/page/%(page)s/' % {"page": i},
            headers=USER_HEADERS,
            # cookies=userConfig.COOKIES,
            data=serialize(post_data),
        )
        resp_json = resp.json()
        one_page_sum = calculate(resp_json)
        all_sum += one_page_sum
        time.sleep(0.2)
    logger.info("最终结果: %s" % all_sum)
    return


if __name__ == '__main__':
    main()
