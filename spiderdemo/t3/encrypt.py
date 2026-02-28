# -*- coding: utf-8 -*-
# @Time    : 2026/2/28 13:25
# @Author  : zhaoxiangpeng
# @File    : encrypt.py

def encryptType(text):
    r = ""
    for s in text:
        code = ord(s)
        r += chr(code + 3)
    return r


def decryptType(text):
    r = ""
    for s in text:
        code = ord(s)
        r += chr(code - 3)
    return r


print(encryptType('1772256485975'))
print(decryptType('surwrexibfkdoohqjh'))
