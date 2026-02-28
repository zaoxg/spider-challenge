# -*- coding: utf-8 -*-
# @Time    : 2026/2/28 13:41
# @Author  : zhaoxiangpeng
# @File    : proto.py

import logging
import json
import time
import base64
import hashlib
from google.protobuf.json_format import MessageToJson
from spiderdemo.t3.protobuf import t3_pb2 as pb
logger = logging.getLogger(__name__)


def parse_proto_base64(base64_data):
    binary_data = base64.b64decode(base64_data)
    return binary_data


def md5(arg):
    m = hashlib.md5()
    m.update(arg.encode())
    return m.hexdigest()


def encryptType(text):
    r = ""
    for s in text:
        code = ord(s)
        r += chr(code + 3)
    return r


def calculate(body: dict):
    datas = body.get('page_data')
    nums = []
    for data in datas:
        nums.append(data)
    sum_num = sum(nums)
    logger.info('%s -> %s' % (nums, sum_num))
    return sum_num


def serialize(body: dict):
    challenge_req = pb.ChallengeRequest()
    challenge_req.page = body.get("page")
    challenge_req.signature = md5(str(body.get("timestamp")))
    challenge_req.timestamp = body.get("timestamp")
    challenge_req.challengetype = encryptType("protobuf_challenge")
    return challenge_req.SerializeToString()


def deserialize(body: bytes):
    challenge_response = pb.ChallengeResponse()
    challenge_response.ParseFromString(body)
    r = MessageToJson(challenge_response)
    return json.loads(r)


def main():
    serialize(dict(page=2, timestamp=int(time.time() * 1000)))


if __name__ == '__main__':
    b1 = parse_proto_base64('CgUIARCfGwoFCAIQ3RsKBQgDEOolCgUIBBDxIwoFCAUQnxMKBQgGEJ1LCgUIBxCxRwoFCAgQtDkKBQgJEKwiCgUIChDfQBBkGAsguOrumcoz')
    print(deserialize(b1))
    b2 = parse_proto_base64(
        'c3ludGF4ID0gInByb3RvMyI7CgpwYWNrYWdlIGF1dGhlbnRpY2F0aW9uOwoKLy8g6K+35rGC5raI5oGv5qC85byPCm1lc3NhZ2UgQ2hhbGxlbmdlUmVxdWVzdCB7CiAgaW50MzIgcGFnZSA9IDE7ICAgICAgICAgICAgLy8g6K+35rGC55qE6aG156CBCiAgc3RyaW5nIGNoYWxsZW5nZXR5cGUgPSAyOyAvLyDmjJHmiJjnsbvlnosKICBpbnQ2NCB0aW1lc3RhbXAgPSAzOyAgICAgICAvLyDml7bpl7TmiLPvvIzpmLLmraLph43mlL7mlLvlh7sKICBzdHJpbmcgc2lnbmF0dXJlID0gNDsgICAgICAvLyDor7fmsYLnrb7lkI0gCn0KCi8vIOWTjeW6lOa2iOaBr+agvOW8jwptZXNzYWdlIENoYWxsZW5nZVJlc3BvbnNlIHsKICByZXBlYXRlZCBOdW1iZXJEYXRhIG51bWJlcnMgPSAxOyAvLyDmlbDlrZfliJfooagKICBpbnQzMiB0b3RhbF9wYWdlcyA9IDI7ICAgICAgICAgICAvLyDmgLvpobXmlbAKICBpbnQzMiBjdXJyZW50X3BhZ2UgPSAzOyAgICAgICAgICAvLyDlvZPliY3pobXnoIEKICBpbnQ2NCB0aW1lc3RhbXAgPSA0OyAgICAgICAgICAgICAvLyDlk43lupTml7bpl7TmiLMKICBzdHJpbmcgc2lnbmF0dXJlID0gNTsgICAgICAgICAgICAvLyDlk43lupTnrb7lkI0KfQoKLy8g5Y2V5Liq5pWw5a2X5pWw5o2uCm1lc3NhZ2UgTnVtYmVyRGF0YSB7CiAgaW50MzIgaWQgPSAxOyAgICAvLyDmlbDlrZdJRAogIGludDMyIHZhbHVlID0gMjsgLy8g5pWw5a2X5YC8Cn0=')
    print(deserialize(b2))
