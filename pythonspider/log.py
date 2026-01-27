# -*- coding: utf-8 -*-
# @Time    : 2026/1/26 14:12
# @Author  : zhaoxiangpeng
# @File    : log.py
import logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)
logging.getLogger("urllib3").setLevel(logging.WARNING)
logging.getLogger("fontTools").setLevel(logging.WARNING)
