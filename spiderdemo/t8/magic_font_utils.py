# fontTools
# pip3 install fontTools
import base64
import os
from io import BytesIO

from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont, newTable
import random

from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
import xml.etree.ElementTree as ET
# from unspider.AntiSpider.AntiSpider import settings


def randomize_cmap(cmap):
    """
    打乱随机映射表
    :param cmap:
    :return:
    """
    unicode_keys = list(cmap.keys())
    glyph_names = list(cmap.values())
    random.shuffle(glyph_names)
    new_cmap = dict(zip(unicode_keys, glyph_names))
    return new_cmap


def get_map_string_by_path(input_string, path=os.path.join(settings.BASE_DIR, "static", "font",
                                                           "Courier_New_Magic.ttf")):
    """
    通过input_string 获取cmap中的映射 字符串 重载
    :param path:
    :param input_string:
    :return:
    """
    font_test = TTFont(path)
    mapped_str = map_string(input_string, font_test['cmap'].getBestCmap())
    return mapped_str


def map_string(input_string, new_cmap):
    """
    通过input_string 获取cmap中的映射 字符串
    :param input_string:
    :param new_cmap:
    :return:
    """
    fft_mapping = {
        "@": "at",
        ".": "period",
        "0": "zero",
        "1": "one",
        "2": "two",
        "3": "three",
        "4": "four",
        "5": "five",
        "6": "six",
        "7": "seven",
        "8": "eight",
        "9": "nine",
        "nonbreakingspace": " ",
    }
    # kv 反转
    new_cmap_inverted_dict = {v: k for k, v in new_cmap.items()}
    new_cmap_str = ''
    for char in input_string:
        if char in fft_mapping:
            char = fft_mapping[char]
        if char == " ":
            char = "nonbreakingspace"
        new_cmap_str += chr(new_cmap_inverted_dict[char])
    return new_cmap_str


def update_cmap_table(font, new_cmap):
    """
    更新字体映射
    :param font:
    :param new_cmap:
    :return:
    """
    new_cmap_table = newTable('cmap')
    new_cmap_table.tableVersion = 0
    new_cmap_table.tables = []
    sub_table = CmapSubtable.newSubtable(4)
    sub_table.platformID = 3
    sub_table.platEncID = 1
    sub_table.language = 0
    sub_table.cmap = new_cmap
    new_cmap_table.tables.append(sub_table)
    font['cmap'] = new_cmap_table


def modify_glyph_coordinates(font):
    """
    虚化字体
    :param font:
    :return:
    """
    glyf_table = font['glyf']
    # 修改字型的坐标
    for glyph_name in font.getGlyphOrder():
        if glyph_name in [".null", ".null#1", "nonbreakingspace", ".notdef"]:
            continue
        glyph = glyf_table[glyph_name]
        new_coordinates = [(x, y + random.randint(-5, 5)) for x, y in glyph.coordinates]
        pen = TTGlyphPen(glyf_table)
        pen.moveTo(new_coordinates[0])
        for coord in new_coordinates[1:]:
            pen.lineTo(coord)
        pen.closePath()
        glyf_table[glyph_name] = pen.glyph()


def remove_xml_comments(root):
    """
    递归删除xml中所有生成的注释
    :param root:
    :return:
    """
    for element in list(root):
        if isinstance(element.tag, str) and element.tag == 'comment':
            root.remove(element)
        else:
            remove_xml_comments(element)


def modify_xml_mapping(xml_bytes_io):
    """
    修改xml备注
    :param xml_bytes_io:
    :return:
    """
    replace_list = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q',
                    'R', 'S', 'T',
                    'U', 'V', 'W', 'X', 'Y', 'Z', 'a', 'at', 'b', 'c', 'd', 'e', 'eight', 'f', 'five',
                    'four', 'g', 'h',
                    'i', 'j', 'k', 'l', 'm', 'n', 'nine', 'nonbreakingspace', 'o', 'one', 'p', 'period',
                    'q', 'r', 's',
                    'seven', 'six', 't', 'three', 'two', 'u', 'v', 'w', 'x', 'y', 'z', 'zero']
    xml_str = xml_bytes_io.read().decode("utf-8")
    for num, char in enumerate(replace_list):
        xml_str = xml_str.replace(f'name="{char}"', f'name="{num}"')
    xml_bytes_io.seek(0)
    xml_bytes_io.write(xml_str.encode())


def import_xml_to_font(xml_bytes_io, output_filename):
    """
    导入xml
    :param xml_bytes_io:
    :param output_filename:
    :return:
    """
    # 从 XML 文件中导入字体并保存为 TTF 文件
    xml_bytes_io.seek(0)
    font = TTFont()
    font.importXML(xml_bytes_io)

    xml_bytes_io = BytesIO()
    font.save(xml_bytes_io)
    xml_bytes_io.seek(0)
    return xml_bytes_io.read()


def product_ttf():
    font = TTFont("Courier New.ttf")
    cmap = font['cmap'].getBestCmap()
    new_cmap = randomize_cmap(cmap)

    update_cmap_table(font, new_cmap)

    # 修改字体文件的坐标
    modify_glyph_coordinates(font)

    font_io = BytesIO()
    font.save(font_io)
    font_io.seek(0)

    xml_io = BytesIO()
    font.saveXML(xml_io)
    xml_io.seek(0)

    # 删除XML中的注释
    tree = ET.parse(xml_io)
    root = tree.getroot()
    remove_xml_comments(root)

    xml_bytes = BytesIO()
    tree.write(xml_bytes)
    xml_bytes.seek(0)

    # 修改XML映射
    modify_xml_mapping(xml_bytes)

    font_bytes = import_xml_to_font(xml_bytes, "Courier Ner Cmap update.ttf")
    base64_font = base64.b64encode(font_bytes).decode()
    return base64_font, new_cmap


if __name__ == '__main__':
    input_str = 'wyt@gmail.com'
    font = TTFont("Courier New V1.ttf")
    cmap = randomize_cmap(font['cmap'].getBestCmap())
    mapped_str = map_string(input_str, cmap)
    print(mapped_str)
    update_cmap_table(font, cmap)
    font.save("Courier New Magic.ttf")
