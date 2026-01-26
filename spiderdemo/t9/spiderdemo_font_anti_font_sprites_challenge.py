import re
import base64
import logging
from io import BytesIO
import pytesseract
from PIL import Image, ImageFilter, ImageOps
logger = logging.getLogger(__name__)
logging.getLogger("PIL").setLevel(logging.WARNING)
logging.getLogger("pytesseract").setLevel(logging.WARNING)
logging.getLogger("urllib3").setLevel(logging.WARNING)
pytesseract.pytesseract.tesseract_cmd = r"D:\Package\Tesseract-OCR\tesseract.exe"


def b64img2bytesio(img_base64: str) -> BytesIO:
    """
    :param img_base64: base64 字符串（不含 data:image/xxx;base64, 前缀）
    :return:
    """
    if img_base64.startswith('data:'):
        img_base64 = re.sub('^data:image/.+;base64,', '', img_base64)

    # 解码 base64
    img_data = base64.b64decode(img_base64)

    # 转成 BytesIO 对象
    img_stream = BytesIO(img_data)
    return img_stream


def img_transform(b64_img):
    img_stream = b64img2bytesio(b64_img)
    img = Image.open(img_stream)
    # === 预处理 ===
    # 转灰度
    gray = img.convert("L")
    # 二值化
    binary = gray.point(lambda x: 0 if x < 150 else 255, "1")
    # 去噪（可选）
    binary = binary.filter(ImageFilter.MedianFilter())
    s = pytesseract.image_to_string(binary, config="--psm 6 digits")
    logger.debug("识别结果: %s" % s)
    return s


true = True
RESPONSE_BODY = {
    "success": true,
    "challenge_type": "font_sprites_challenge",
    "page_data": [
        "<div class='sprite class8777'></div><div class='sprite class9160'></div><div class='sprite class4021'></div><div class='sprite class4021'></div>",
        "<div class='sprite class8457'></div><div class='sprite class9160'></div><div class='sprite class9160'></div><div class='sprite class4021'></div>",
        "<div class='sprite class4021'></div><div class='sprite class8777'></div><div class='sprite class4561'></div><div class='sprite class9356'></div>",
        "<div class='sprite class3839'></div><div class='sprite class8457'></div><div class='sprite class4021'></div><div class='sprite class8777'></div>",
        "<div class='sprite class8777'></div><div class='sprite class3839'></div><div class='sprite class3613'></div><div class='sprite class9160'></div>",
        "<div class='sprite class9356'></div><div class='sprite class4021'></div><div class='sprite class8457'></div><div class='sprite class8777'></div>",
        "<div class='sprite class3616'></div><div class='sprite class8777'></div><div class='sprite class8189'></div><div class='sprite class3616'></div>",
        "<div class='sprite class8457'></div><div class='sprite class8189'></div><div class='sprite class3616'></div><div class='sprite class9160'></div>",
        "<div class='sprite class9356'></div><div class='sprite class4021'></div><div class='sprite class3839'></div><div class='sprite class8189'></div>",
        "<div class='sprite class3616'></div><div class='sprite class8189'></div><div class='sprite class8189'></div><div class='sprite class3613'></div>"
    ],
    "current_page": 3,
    "total_pages": 100,
    "sprite": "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",
    "css_code": "<style>.class8777{background-position: -158px 0;}\n.class9160{background-position: -258px 0;}\n.class4021{background-position: -108px 0;}\n.class4021{background-position: -108px 0;}\n.class8457{background-position: -308px 0;}\n.class9160{background-position: -258px 0;}\n.class9160{background-position: -258px 0;}\n.class4021{background-position: -108px 0;}\n.class4021{background-position: -108px 0;}\n.class8777{background-position: -158px 0;}\n.class4561{background-position: -8px 0;}\n.class9356{background-position: -458px 0;}\n.class3839{background-position: -358px 0;}\n.class8457{background-position: -308px 0;}\n.class4021{background-position: -108px 0;}\n.class8777{background-position: -158px 0;}\n.class8777{background-position: -158px 0;}\n.class3839{background-position: -358px 0;}\n.class3613{background-position: -58px 0;}\n.class9160{background-position: -258px 0;}\n.class9356{background-position: -458px 0;}\n.class4021{background-position: -108px 0;}\n.class8457{background-position: -308px 0;}\n.class8777{background-position: -158px 0;}\n.class3616{background-position: -208px 0;}\n.class8777{background-position: -158px 0;}\n.class8189{background-position: -408px 0;}\n.class3616{background-position: -208px 0;}\n.class8457{background-position: -308px 0;}\n.class8189{background-position: -408px 0;}\n.class3616{background-position: -208px 0;}\n.class9160{background-position: -258px 0;}\n.class9356{background-position: -458px 0;}\n.class4021{background-position: -108px 0;}\n.class3839{background-position: -358px 0;}\n.class8189{background-position: -408px 0;}\n.class3616{background-position: -208px 0;}\n.class8189{background-position: -408px 0;}\n.class8189{background-position: -408px 0;}\n.class3613{background-position: -58px 0;}\n</style>",
    "message": "\u6210\u529f\u83b7\u53d6\u7b2c3\u9875\u6570\u636e (font_sprites_challenge) - \u5df2\u5e94\u7528CSS\u7cbe\u7075\u56fe\u53cd\u722c\u6280\u672f"
}


def parse_css_code(string):
    string = string.replace("<style>", "").replace("</style>", "").strip()
    pattern = re.compile(r'.(class\d+){background-position: (-\d+)px 0;}')
    css_codes = string.split("\n")
    r = {}
    for css_code in css_codes:
        match = pattern.search(css_code)
        value = int(match.group(2))
        idx = int((-value - 8) / 50)
        r[match.group(1)] = idx
    return r


def parse_page_row(string):
    pattern = re.compile(r'(class\d+)')
    string_alias_list = string.strip().split('</div>')
    r = []
    for string_alias in string_alias_list:
        if not string_alias:
            continue
        p = pattern.search(string_alias).group(1)
        r.append(p)
    return r


def parse_page_data(datas: list):
    r = []
    for data in datas:
        o = parse_page_row(data)
        r.append(o)
    return r


def calculate(body: dict):
    ssss = img_transform(body.get("sprite"))
    if set(list(ssss.strip())).__len__() != 10:
        logger.warning("识别结果有误")
        ssss = img_transform(body.get("sprite"))
    string_map = {k: v for k, v in enumerate(list(ssss.strip()))}

    css = parse_css_code(body.get("css_code"))
    lines = parse_page_data(body.get("page_data"))
    nums = []
    for line in lines:
        num_str = ''.join([string_map[css.get(d)] for d in line])
        num = int(num_str)
        nums.append(num)
    sum_num = sum(nums)
    logger.debug('%s -> %s' % (nums, sum_num))
    return sum_num


def main():
    calculate(RESPONSE_BODY)


if __name__ == '__main__':
    main()
