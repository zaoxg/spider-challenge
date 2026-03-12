# -*- coding: utf-8 -*-
# @Time    : 2026/3/2 14:13
# @Author  : zhaoxiangpeng
# @File    : stitch.py
import base64
import logging
import itertools
from typing import Tuple, List, Dict
import numpy as np
import matplotlib.pyplot as plt
import cv2

logging.basicConfig(level=logging.DEBUG)
logging.getLogger('matplotlib').setLevel(logging.WARNING)
logging.getLogger('PIL').setLevel(logging.WARNING)
logger = logging.getLogger(__name__)


class Stitch:
    def __init__(
            self,
            images,
            colSize: int = 2,
            rowSize: int = 2,
            **kwargs
    ):
        self.cv_img = images
        self.colSize = colSize
        self.rowSize = rowSize

        self.part_height, self.part_width = None, None

    @classmethod
    def from_base64(cls, image_b64, **kwargs):
        imgString = base64.b64decode(image_b64)
        nparr = np.fromstring(string=imgString, dtype=np.uint8)
        image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        return cls(image, **kwargs)

    @classmethod
    def from_filename(cls, filename, **kwargs):
        image = cv2.imread(filename)
        return cls(image, **kwargs)

    @staticmethod
    def show_images(images: list, title='') -> None:
        if title != '':
            print(title)
        n: int = len(images)
        f = plt.figure()
        for i in range(n):
            f.add_subplot(1, n, i + 1)
            img_bgr = images[i]
            img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
            plt.imshow(img_rgb)
        plt.show(block=True)

    def getSize(self, p) -> Tuple[int, int, int]:
        """
        获取图像基本信息
        :param p:
        :return:
        """
        sum_rows = p.shape[0]
        sum_cols = p.shape[1]
        channels = p.shape[2]
        return sum_rows, sum_cols, channels

    def cutting(self, part_width: int, part_height: int) -> Tuple[Dict[int, np.ndarray], Dict[int, Tuple[int, int]]]:
        """
        对大图进行裁切
        :param part_width: 小块的宽px
        :param part_height: 小块的高px
        :return: 小块的原始顺序索引，小块的原始位置
        """
        imgIdx = 0
        imgLocation = dict()
        imgStorage = dict()
        for row in range(self.rowSize):
            for col in range(self.colSize):
                imgIdx += 1
                imgLocation[imgIdx] = (row, col)
                pointXStart = col * part_width
                pointYStart = row * part_height
                pointXEnd = pointXStart + part_width
                pointYEnd = pointYStart + part_height
                # 第一个维度（:）代表图像的高度（或行数）
                # 第二个维度（:）代表图像的宽度（或列数）
                small_img = self.cv_img[pointYStart:pointYEnd, pointXStart:pointXEnd]
                imgStorage[imgIdx] = small_img
                self.show_images([small_img])
        return imgStorage, imgLocation

    def imgMerge(self, imgList: List[np.ndarray], part_width: int, part_height: int):
        """
        对图像进行拼接
        :return:
        """
        final_matrix = np.zeros_like(self.cv_img)
        # 根据顺序计算位置
        for row in range(self.rowSize):
            for col in range(self.colSize):
                pointXStart = col * part_width
                pointYStart = row * part_height
                pointXEnd = pointXStart + part_width
                pointYEnd = pointYStart + part_height
                pass

    def fillLocation(self, canvas: np.ndarray, block: np.ndarray, location: Tuple[int, int]):
        """
        把block填充到canvas的(location)
        :param canvas:
        :param block: 小块的图像
        :param location:
        :return:
        """
        row, col = location
        pointXStart = col * self.part_width
        pointYStart = row * self.part_height
        pointXEnd = pointXStart + self.part_width
        pointYEnd = pointYStart + self.part_height
        canvas[pointYStart:pointYEnd, pointXStart:pointXEnd] = block

    def changeLocation(self, locations, shard_list, shard_location):
        """
        交换位置
        [1, 2, 3, 4, 5, 6, 7, 8] -> [1, 6, 3, 4, 5, 2, 7, 8]
        :return:
        """
        locations = [1, 6, 3, 4, 5, 2, 7, 8]
        final_matrix = np.zeros_like(self.cv_img)
        for loc in locations:
            new_img = self.imgRotate(shard_list[loc], -90 * c[loc])
            self.fillLocation(canvas=final_matrix, block=new_img, location=shard_location[loc])

    def imgRotate(self, img: cv2.typing.MatLike, angle: int = -90):
        """
        :param img:
        :param angle: 正值逆时针，负值顺时针
        :return:
        """
        # 获取图像尺寸
        h, w = img.shape[:2]

        # 计算旋转中心（图像中心）
        center = (w // 2, h // 2)

        # 获取旋转矩阵（逆时针90度）
        rotation_matrix = cv2.getRotationMatrix2D(center, angle, 1.0)

        # 应用仿射变换
        # 注意：旋转后的图像尺寸会改变，需要重新计算
        rotated = cv2.warpAffine(img, rotation_matrix, (h, w))

        return rotated

    def getCombination(self, elements: list):
        """
        获取到可能的组合
        :param elements:
        :return:
        """
        shardSize = self.rowSize * self.colSize
        # 生成所有次数组合
        times_combinations = list(itertools.product(range(4), repeat=shardSize))

        # 将次数组合与元素关联
        operation_plans = []
        for combo in times_combinations:
            # 创建字典：{元素1: 次数1, 元素2: 次数2, ...}
            plan = {elements[i]: combo[i] for i in range(shardSize)}
            operation_plans.append(plan)
            print(plan)
        logger.debug("共有%s种交换方式" % len(operation_plans))
        return operation_plans

    def imgPreprocessing(self):
        """
        图预处理
        :return:
        """
        # 获取小图的长宽
        sum_rows, sum_cols, channels = self.getSize(self.cv_img)
        logger.debug('样本图 高度: %s 宽度: %s 通道: %s' % (sum_rows, sum_cols, channels))
        part_height, part_width = round(sum_rows / self.rowSize), round(sum_cols / self.colSize)  # 获取到小图的长宽
        self.part_height, self.part_width = part_height, part_width
        # 默认的图进行比对
        # do()
        shard_list, shard_location = self.cutting(part_height=part_height, part_width=part_width)
        final_matrix = np.zeros_like(self.cv_img)

        c = {1: 2, 2: 0, 3: 1, 4: 2}
        for loc in shard_location:
            new_img = self.imgRotate(shard_list[loc], -90 * c[loc])
            self.fillLocation(canvas=final_matrix, block=new_img, location=shard_location[loc])
        self.show_images([final_matrix])
        # 每张小图旋转4次就回到原位
        # 生成所有的可能性

    def getResult(self):
        self.imgPreprocessing()


if __name__ == '__main__':
    stitch = Stitch.from_filename('1111.png')
    # stitch = Stitch.from_filename('0c56dd6a1f0a42fa8d39e6d16606f8af.jpg', colSize=4, rowSize=2)
    stitch.getResult()
    # stitch.getCombination([1, 2, 3, 4])
