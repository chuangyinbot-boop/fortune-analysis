#!/usr/bin/env python3
"""
数字能量测算 - Fortune Analysis Core
包含：手机号码、车牌号码、姓名评分、星座匹配、色彩分析
"""
import sys
import json
import math
from typing import Dict, List, Tuple

# ============ 基础工具函数 ============

def calculate_single_digit(n: int) -> int:
    """递归计算数字根（1-9循环）"""
    while n > 9 and n not in (11, 22, 33):
        n = sum(int(d) for d in str(n))
    return n

def get_number_energy(num_str: str) -> Dict:
    """计算数字能量（综合吉凶）"""
    # 提取所有数字
    digits = [int(c) for c in num_str if c.isdigit()]
    if not digits:
        return {"error": "没有找到数字"}
    
    # 计算各参数
    total = sum(digits)
    digit_count = len(digits)
    
    # 天格：总和数理
    total_energy = calculate_single_digit(total)
    
    # 地格：数字尾数能量
    last_digit = digits[-1] if digits else 0
    last_energy = calculate_single_digit(last_digit)
    
    # 人格：首位+末位
    first_last = (digits[0] * 10 + digits[-1]) if len(digits) >= 2 else digits[0]
    person_energy = calculate_single_digit(first_last)
    
    # 外格：奇数位和
    odd_sum = sum(digits[::2]) if len(digits) > 1 else digits[0]
    outer_energy = calculate_single_digit(odd_sum)
    
    # 基础能量表（81数理）
    energy_meanings = {
        1: {"name": "太极之数", "fortune": "吉", "desc": "万物开泰，吉祥瑞气"},
        2: {"name": "两仪之数", "fortune": "凶", "desc": "阴阳相博，困难重重"},
        3: {"name": "三才之数", "fortune": "吉", "desc": "阴阳和合，繁荣昌盛"},
        4: {"name": "四柱之数", "fortune": "凶", "desc": "日落乌云，破败之象"},
        5: {"name": "五行之数", "fortune": "吉", "desc": "五行俱足，圆满吉祥"},
        6: {"name": "六爻之数", "fortune": "吉", "desc": "六合同春，财禄双收"},
        7: {"name": "七政之数", "fortune": "半吉", "desc": "刚柔兼备，智谋奋进"},
        8: {"name": "八卦之数", "fortune": "吉", "desc": "努力发达，志望必成"},
        9: {"name": "天元之数", "fortune": "凶", "desc": "名利皆空，孤独不幸"},
        11: {"name": "复发之数", "fortune": "吉", "desc": "草木逢春，重放光彩"},
        22: {"name": "磨难之数", "fortune": "凶", "desc": "雨雪纷纷，英雄末路"},
        33: {"name": "花开之数", "fortune": "吉", "desc": "旭日东升，鸾凤相会"},
    }
    
    result = {
        "numbers": num_str,
        "digit_count": digit_count,
        "total_sum": total,
        "analysis": {
            "天格(总和)": energy_meanings.get(total_energy, {"name": "未知", "fortune": "待定", "desc": "需要更多数字"}),
            "地格(尾数)": energy_meanings.get(last_energy, {"name": "未知", "fortune": "待定", "desc": "需要更多数字"}),
            "人格(首尾)": energy_meanings.get(person_energy, {"name": "未知", "fortune": "待定", "desc": "需要更多数字"}),
            "外格(奇位)": energy_meanings.get(outer_energy, {"name": "未知", "fortune": "待定", "desc": "需要更多数字"}),
        }
    }
    
    # 整体评分（1-100）
    scores = []
    for key in ["天格(总和)", "地格(尾数)", "人格(首尾)", "外格(奇位)"]:
        e = result["analysis"][key]
        if e["fortune"] == "吉":
            scores.append(85)
        elif e["fortune"] == "半吉":
            scores.append(65)
        elif e["fortune"] == "凶":
            scores.append(30)
        else:
            scores.append(50)
    
    overall = round(sum(scores) / len(scores))
    result["overall_score"] = overall
    result["overall_fortune"] = "大吉" if overall >= 80 else "吉" if overall >= 65 else "中平" if overall >= 45 else "凶"
    
    return result


def analyze_phone_number(phone: str) -> Dict:
    """手机号码吉凶分析"""
    # 只取最后4位（最具影响力）
    last4 = ''.join(c for c in phone if c.isdigit())[-4:]
    result = get_number_energy(last4)
    result["type"] = "手机号码"
    result["full_number"] = phone
    result["analyzed_part"] = last4
    
    # 额外分析：中间4位
    digits_only = ''.join(c for c in phone if c.isdigit())
    if len(digits_only) >= 8:
        mid4 = digits_only[3:7]
        mid_result = get_number_energy(mid4)
        result["middle_analysis"] = mid_result
    
    return result


def analyze_car_plate(plate: str) -> Dict:
    """车牌号码吉凶分析"""
    # 提取字母和数字（去除省份简称后的部分）
    alphanumeric = ''.join(c for c in plate.upper() if c.isalnum())
    
    if len(alphanumeric) < 5:
        return {"error": "车牌号格式不正确，需要至少5位字母或数字"}
    
    # 取主要部分分析
    main_part = alphanumeric[-5:] if len(alphanumeric) >= 5 else alphanumeric
    result = get_number_energy(main_part)
    result["type"] = "车牌号码"
    result["full_plate"] = plate
    result["analyzed_part"] = main_part
    
    # 字母能量映射
    letter_energy = {
        'A': 1, 'J': 1, 'S': 1,
        'B': 2, 'K': 2, 'T': 2,
        'C': 3, 'L': 3, 'U': 3,
        'D': 4, 'M': 4, 'V': 4,
        'E': 5, 'N': 5, 'W': 5,
        'F': 6, 'O': 6, 'X': 6,
        'G': 7, 'P': 7, 'Y': 7,
        'H': 8, 'Q': 8, 'Z': 8,
        'R': 9, 'I': 9
    }
    
    letters = [c for c in alphanumeric if c.isalpha()]
    if letters:
        letter_nums = [letter_energy.get(c, 0) for c in letters]
        letter_sum = sum(letter_nums)
        result["letter_analysis"] = {
            "letters": ''.join(letters),
            "letter_sum": letter_sum,
            "letter_energy": calculate_single_digit(letter_sum)
        }
    
    return result


def analyze_name(name: str) -> Dict:
    """姓名评分（五格数理）"""
    if not name or len(name.strip()) == 0:
        return {"error": "姓名不能为空"}
    
    name = name.strip()
    
    # 汉字笔画数映射（常用字，简略版）
    strokes = {
        # 1画
        '一': 1, '乙': 1,
        # 2画
        '二': 2, '十': 2, '丁': 2, '厂': 2, '七': 2, '卜': 2, '八': 2, '人': 2, '入': 2, '儿': 2, '七': 2, '几': 2,
        # 3画
        '三': 3, '上': 3, '下': 3, '丸': 3, '乏': 3, '义': 3, '之': 3, '乎': 3, '干': 3, '工': 3, '土': 3, '才': 3, '寸': 3, '大': 3,
        '女': 3, '子': 3, '小': 3, '口': 3, '囗': 3, '山': 3, '川': 3, '巿': 3, '弓': 3, '己': 3, '干': 3,
        # 4画
        '中': 4, '丰': 4, '丹': 4, '为': 4, '之': 4, '予': 4, '井': 4, '五': 4, '屯': 4, '亢': 4, '交': 4, '亥': 4,
        '仁': 4, '什': 4, '片': 4, '化': 4, '仇': 4, '今': 4, '介': 4, '仍': 4, '仔': 4, '工': 4, '巧': 4, '巨': 4,
        '天': 4, '太': 4, '夫': 4, '心': 4, '戈': 4, '手': 4, '文': 4, '日': 4, '曰': 4, '月': 4, '木': 4,
        '欠': 4, '止': 4, '比': 4, '毛': 4, '氏': 4, '水': 4, '火': 4, '爪': 4, '父': 4, '爻': 4, '爿': 4,
        # 5画
        '世': 5, '丙': 5, '丘': 5, '丞': 5, '主': 5, '乍': 5, '乏': 5, '乎': 5, '冬': 5, '北': 5, '卉': 5,
        '半': 5, '占': 5, '卡': 5, '叱': 5, '吆': 5, '加': 5, '叩': 5, '叫': 5, '召': 5, '叭': 5, '可': 5,
        '台': 5, '史': 5, '右': 5, '句': 5, '叮': 5, '吉': 5, '吏': 5, '吐': 5, '向': 5, '名': 5, '合': 5,
        '吃': 5, '吆': 5, '因': 5, '回': 5, '囡': 5, '困': 5, '圻': 5, '址': 5, '均': 5, '坎': 5, '坏': 5,
        '圪': 5, '址': 5, '肚': 5, '大': 5, '天': 5, '太': 5, '夫': 5, '央': 5, '失': 5, '夯': 5, '如': 5,
        '妃': 5, '好自己': 5, '存': 5, '孙': 5, '宇': 5, '宅': 5, '安': 5, '守': 5, '完': 5, '宋': 5,
        '宏': 5, '宕': 5, '尼': 5, '左': 5, '巧': 5, '亘': 5, '市': 5, '布': 5, '平': 5, '幼': 5,
        '庚': 5, '广': 5, '弘': 5, '必': 5, '心': 5, '戈': 5, '户': 5, '手': 5, '支': 5, '攴': 5,
        '文': 5, '斗': 5, '斤': 5, '方': 5, '日': 5, '曰': 5, '月': 5, '木': 5, '欠': 5, '止': 5,
        '歹': 5, '殳': 5, '毋': 5, '比': 5, '毛': 5, '氏': 5, '气': 5, '水': 5, '火': 5, '爸': 5,
        '爻': 5, '爫': 5, '爰': 5, '爸': 5, '片': 5, '牛': 5, '犬': 5, '王': 5,
    }
    
    # 简化：按字符数估算（实际应用需查表）
    def get_stroke(char: str) -> int:
        if char in strokes:
            return strokes[char]
        # 未知汉字按康熙字典估算（粗略）
        return 10  # 默认
    
    # 五格计算（假设单名/双名）
    chars = list(name.replace(' ', ''))
    char_count = len(chars)
    
    if char_count == 1:
        family_name = 0  # 无姓
        given_name = chars[0]
        tian = get_stroke(chars[0])
        ren = get_stroke(chars[0])
        di = 0
        wai = 0
    elif char_count == 2:
        family_name = 0  # 无姓
        tian = get_stroke(chars[0])
        ren = get_stroke(chars[0]) + get_stroke(chars[1])
        di = get_stroke(chars[1])
        wai = 0
    elif char_count >= 3:
        # 假设格式：姓+名1+名2
        tian = get_stroke(chars[0])
        ren = get_stroke(chars[0]) + get_stroke(chars[-1])
        di = get_stroke(chars[1]) if char_count >= 2 else 0
        wai = sum(get_stroke(c) for c in chars[1:]) if char_count > 2 else 0
    
    # 笔画数转天运数
    def stroke_to_energy(n: int) -> Dict:
        meanings = {
            1: ("繁荣", "吉"), 2: ("破败", "凶"), 3: ("吉祥", "吉"),
            4: ("散离", "凶"), 5: ("种立", "吉"), 6: ("安稳", "吉"),
            7: ("刚强", "半吉"), 8: ("口才", "半吉"), 9: ("破坏", "凶"),
            10: ("死别", "凶"), 11: ("重厚", "吉"), 12: ("破败", "凶"),
            13: ("英迈", "吉"), 14: ("沦落", "凶"), 15: ("福寿", "吉"),
            16: ("厚德", "吉"), 17: ("刚强", "半吉"), 18: ("权威", "半吉"),
            19: ("多难", "凶"), 20: ("屋漏", "凶"), 21: ("分离", "凶"),
            22: ("磨难", "凶"), 23: ("壮丽", "吉"), 24: ("沦落", "凶"),
            25: ("英迈", "半吉"), 26: ("变怪", "凶"), 27: ("孤独", "凶"),
            28: ("离散", "凶"), 29: ("智谋", "半吉"), 30: ("死别", "凶"),
            31: ("春日", "吉"), 32: ("宝马", "吉"), 33: ("奸滑", "凶"),
            34: ("破灭", "凶"), 35: ("安稳", "吉"), 36: ("波澜", "凶"),
            37: ("安稳", "吉"), 38: ("磨砺", "半吉"), 39: ("荣达", "吉"),
            40: ("凶祸", "凶"), 41: ("德望", "吉"), 42: ("十九", "凶"),
            43: ("荣达", "吉"), 44: ("烦闷", "凶"), 45: ("德载", "吉"),
            46: ("载震", "半吉"), 47: ("结果", "吉"), 48: ("英敏", "吉"),
            49: ("交恶", "凶"), 50: ("小过", "凶"), 51: ("成敗", "半吉"),
            52: ("有德", "吉"), 53: ("伏象", "凶"), 54: ("悲パ", "凶"),
            55: ("善恶", "半吉"), 56: ("近宰", "半吉"), 57: ("努力", "半吉"),
            58: ("晚聚", "半吉"), 59: ("困难", "凶"), 60: ("散离", "凶"),
        }
        key = n % 60 if n > 60 else n
        return meanings.get(key, ("未知", "待定"))
    
    tian_info = stroke_to_energy(tian)
    ren_info = stroke_to_energy(ren)
    di_info = stroke_to_energy(di)
    wai_info = stroke_to_energy(wai) if wai > 0 else ("无", "无")
    
    # 三才配置（天-人-地）
    sancai = {
        ("吉", "吉", "吉"): ("大吉配置", 95),
        ("吉", "吉", "半吉"): ("吉配置", 85),
        ("吉", "半吉", "吉"): ("吉配置", 85),
        ("半吉", "吉", "吉"): ("吉配置", 85),
        ("凶", "凶", "凶"): ("大凶配置", 15),
        ("凶", "吉", "凶"): ("凶配置", 25),
    }
    
    key3 = (tian_info[1], ren_info[1], di_info[1])
    sancai_result = sancai.get(key3, ("平配置", 60))
    
    result = {
        "name": name,
        "char_count": char_count,
        "five_grids": {
            "天格(姓笔画)": {"value": tian, "meaning": tian_info[0], "fortune": tian_info[1]},
            "人格(姓+名1)": {"value": ren, "meaning": ren_info[0], "fortune": ren_info[1]},
            "地格(名笔画)": {"value": di, "meaning": di_info[0], "fortune": di_info[1]},
            "外格(名合计)": {"value": wai, "meaning": wai_info[0], "fortune": wai_info[1]},
        },
        "san_cai": sancai_result[0],
        "overall_score": sancai_result[1],
        "overall_fortune": "大吉" if sancai_result[1] >= 80 else "吉" if sancai_result[1] >= 65 else "中平" if sancai_result[1] >= 45 else "凶"
    }
    
    return result


def chinese_zodiac_match(zodiac1: str, zodiac2: str) -> Dict:
    """生肖匹配分析"""
    # 十二生肖
    zodiac_list = ['鼠', '牛', '虎', '兔', '龙', '蛇', '马', '羊', '猴', '鸡', '狗', '猪']
    
    # 生肖五行属性
    zodiac_elements = {
        '鼠': '水', '牛': '土', '虎': '木', '兔': '木',
        '龙': '土', '蛇': '火', '马': '火', '羊': '土',
        '猴': '金', '鸡': '金', '狗': '土', '猪': '水'
    }
    
    # 生肖相合表（得分高）
    zodiac_harmony = {
        ('鼠', '牛'): (85, '相亲相爱，同心一体'),
        ('鼠', '龙'): (90, '默契十足，互相促进'),
        ('鼠', '猴'): (88, '珠联璧合，共创大业'),
        ('牛', '蛇'): (90, '互相理解，相依相偎'),
        ('牛', '鸡'): (85, '安定生活，美满幸福'),
        ('虎', '马'): (92, '天赐良缘，财运亨通'),
        ('虎', '狗'): (88, '忠诚相待，共同发展'),
        ('兔', '羊'): (95, '大吉配置，幸福美满'),
        ('兔', '猪'): (85, '互敬互爱，白头偕老'),
        ('龙', '鸡'): (85, '荣华富贵，名利双收'),
        ('龙', '猴'): (90, '天生一对，智慧卓越'),
        ('蛇', '猴'): (82, '互相启发，智慧增长'),
        ('马', '羊'): (90, '百年好合，子孙满堂'),
        ('猴', '蛇'): (85, '思维敏捷，创意无限'),
        ('狗', '虎'): (88, '互相尊重，友情深厚'),
    }
    
    # 生肖相冲表（得分低）
    zodiac_conflict = {
        ('鼠', '马'): 35, ('牛', '羊'): 40, ('虎', '猴'): 38,
        ('兔', '鸡'): 40, ('龙', '狗'): 35, ('蛇', '猪'): 42,
    }
    
    # 相刑
    zodiac_punishment = {
        ('虎', '蛇', '猴'): 45, ('鼠', '兔', '马'): 48,
        ('龙', '狗', '牛'): 45, ('蛇', '猪', '虎'): 42,
    }
    
    def find_zodiac(z: str) -> str:
        for zod in zodiac_list:
            if zod in z:
                return zod
        return None
    
    z1 = find_zodiac(zodiac1)
    z2 = find_zodiac(zodiac2)
    
    if not z1 or not z2:
        return {"error": f"无法识别生肖，请输入正确的生肖：{'/'.join(zodiac_list)}"}
    
    if z1 == z2:
        return {
            "type": "生肖匹配",
            "zodiac1": z1,
            "zodiac2": z2,
            "match_score": 60,
            "level": "★★★☆☆",
            "element1": zodiac_elements.get(z1, "未知"),
            "element2": zodiac_elements.get(z2, "未知"),
            "same_zodiac": True,
            "advice": "同年同生肖，兴趣爱好相近，但有时过于相似缺乏新鲜感。需注意保持独立空间。"
        }
    
    # 检查相合（用原始顺序，字典同时支持正反查）
    harmony_result = zodiac_harmony.get((z1, z2)) or zodiac_harmony.get((z2, z1))
    conflict_result = zodiac_conflict.get((z1, z2)) or zodiac_conflict.get((z2, z1))
    
    if harmony_result:
        score, reason = harmony_result
        level = "★★★★★" if score >= 90 else "★★★★☆"
        return {
            "type": "生肖匹配",
            "zodiac1": z1,
            "zodiac2": z2,
            "match_score": score,
            "level": level,
            "element1": zodiac_elements.get(z1, "未知"),
            "element2": zodiac_elements.get(z2, "未知"),
            "relation": "相合",
            "advice": f"【上等婚配】{reason}"
        }
    
    if conflict_result:
        level = "★★☆☆☆" if conflict_result < 40 else "★★★☆☆"
        return {
            "type": "生肖匹配",
            "zodiac1": z1,
            "zodiac2": z2,
            "match_score": conflict_result,
            "level": level,
            "element1": zodiac_elements.get(z1, "未知"),
            "element2": zodiac_elements.get(z2, "未知"),
            "relation": "相冲",
            "advice": "【下等婚配】存在较大差异，需要双方共同努力克服天生对立。宜晚婚，婚后多沟通包容。"
        }
    
    # 普通配置
    e1, e2 = zodiac_elements.get(z1, ""), zodiac_elements.get(z2, "")
    # 五行相生相克
    sheng = [('木','火'), ('火','土'), ('土','金'), ('金','水'), ('水','木')]
    ke = [('木','土'), ('火','金'), ('土','水'), ('金','木'), ('水','火')]
    
    score = 55
    relation = "中等"
    advice = "【中等婚配】属相无冲无合，属于平淡型婚姻。需要双方共同经营，互相体谅。"
    
    if (e1, e2) in sheng or (e2, e1) in sheng:
        score = 72
        relation = "相生"
        advice = "【中上婚配】五行相生，互相促进，相处和谐，财运与健康运都不错。"
    elif (e1, e2) in ke or (e2, e1) in ke:
        score = 45
        relation = "相克"
        advice = "【中下婚配】五行相克，存在天生排斥，需要注意化解，可佩带相应饰品调节。"
    
    level = "★★★★☆" if score >= 72 else "★★★☆☆" if score >= 55 else "★★☆☆☆"
    return {
        "type": "生肖匹配",
        "zodiac1": z1,
        "zodiac2": z2,
        "match_score": score,
        "level": level,
        "element1": e1,
        "element2": e2,
        "relation": relation,
        "advice": advice
    }


def bazi_match(bazi1: str, bazi2: str) -> Dict:
    """八字匹配分析（简化版）"""
    # 简化：基于年柱天干分析
    heavenly_stems = ['甲', '乙', '丙', '丁', '戊', '己', '庚', '辛', '壬', '癸']
    earthly_branches = ['子', '丑', '寅', '卯', '辰', '巳', '午', '未', '申', '酉', '戌', '亥']
    
    # 天干五合（得分高）
    stem_harmony = {
        ('甲', '己'): (88, '中正之合，厚重诚实'),
        ('乙', '庚'): (85, '仁义之合，刚柔并济'),
        ('丙', '辛'): (82, '威严之合，支配得当'),
        ('丁', '壬'): (80, '淫慝之合，有情无情'),
        ('戊', '癸'): (78, '无情之合，纯阴纯阳'),
    }
    
    # 天干相冲（得分低）
    stem_conflict = {
        ('甲', '庚'): 40, ('乙', '辛'): 40,
        ('丙', '壬'): 45, ('丁', '癸'): 45,
    }
    
    # 天干相生
    stem_sheng = {
        ('甲', '丙'): 75, ('甲', '丁'): 70,
        ('乙', '丙'): 68, ('乙', '丁'): 72,
        ('丙', '戊'): 70, ('丙', '己'): 72,
        ('丁', '戊'): 65, ('丁', '己'): 70,
        ('戊', '庚'): 68, ('戊', '辛'): 72,
        ('己', '庚'): 65, ('己', '辛'): 68,
        ('庚', '壬'): 70, ('庚', '癸'): 65,
        ('辛', '壬'): 72, ('辛', '癸'): 75,
        ('壬', '甲'): 70, ('壬', '乙'): 65,
        ('癸', '甲'): 72, ('癸', '乙'): 70,
    }
    
    # 地支三合
    branch_threesome = {
        ('申', '子', '辰'): 90, ('巳', '酉', '丑'): 88,
        ('寅', '午', '戌'): 85, ('亥', '卯', '未'): 85,
    }
    
    # 地支六冲
    branch_conflict = {
        ('子', '午'): 40, ('丑', '未'): 42, ('寅', '申'): 45,
        ('卯', '酉'): 40, ('辰', '戌'): 42, ('巳', '亥'): 45,
    }
    
    def parse_bazi(bazi: str) -> Dict:
        """解析八字（简化版，只取年柱）"""
        bazi = bazi.strip()
        stem = ''
        branch = ''
        
        # 支持 "甲子" 直接格式
        for s in heavenly_stems:
            if s in bazi:
                stem = s
                break
        for b in earthly_branches:
            if b in bazi:
                branch = b
                break
        
        # 支持 "1990年" 格式，转换为属相
        zodiac_to_branch = {
            '鼠': '子', '牛': '丑', '虎': '寅', '兔': '卯',
            '龙': '辰', '蛇': '巳', '马': '午', '羊': '未',
            '猴': '申', '鸡': '酉', '狗': '戌', '猪': '亥'
        }
        zodiac_to_stem = {
            '鼠': '甲', '牛': '乙', '虎': '丙', '兔': '丁',
            '龙': '戊', '蛇': '己', '马': '庚', '羊': '辛',
            '猴': '壬', '鸡': '癸', '狗': '甲', '猪': '乙'
        }
        
        import re
        year_match = re.search(r'(19\d{2}|20\d{2})', bazi)
        if year_match:
            year = int(year_match.group(1))
            # 年干计算：甲申年 = 6
            stem_idx = (year - 4) % 10
            branch_idx = (year - 4) % 12
            stem = heavenly_stems[stem_idx]
            branch = earthly_branches[branch_idx]
        
        # 支持 "属虎" 格式
        for zodiac, br in zodiac_to_branch.items():
            if zodiac in bazi or f'属{zodiac}' in bazi:
                branch = br
                stem = zodiac_to_stem.get(zodiac, stem)
                break
        
        return {"stem": stem, "branch": branch, "raw": bazi}
    
    p1 = parse_bazi(bazi1)
    p2 = parse_bazi(bazi2)
    
    if not p1["stem"] or not p2["stem"]:
        return {
            "error": f"八字格式不正确，请输入如：1990年属鼠(庚午)。可用格式：甲子、鼠年等"
        }
    
    # 检查天干五合（原始顺序查找，再反向查找）
    stem_pair = (p1["stem"], p2["stem"])
    harmony = stem_harmony.get(stem_pair) or stem_harmony.get((p2["stem"], p1["stem"]))
    
    # 天干相冲
    conflict = stem_conflict.get(stem_pair) or stem_conflict.get((p2["stem"], p1["stem"]))
    
    # 天干相生
    sheng = stem_sheng.get(stem_pair) or stem_sheng.get((p2["stem"], p1["stem"]))
    
    # 计算综合得分
    score = 55  # 基础分
    details = []
    
    # 天干合（双向查找已在上方完成）
    if harmony:
        score = harmony[0]
        details.append(f"天干{''.join(stem_pair)}合：{harmony[1]}（+{harmony[0]-55}）")
    
    # 天干冲
    elif conflict:
        score = conflict
        details.append(f"天干{''.join(stem_pair)}冲：不利组合（-{55-conflict}）")
    
    # 天干生
    elif sheng:
        score = sheng
        details.append(f"天干{''.join(stem_pair)}相生：互相促进（+{sheng-55}）")
    
    # 地支冲
    if p1["branch"] and p2["branch"]:
        branch_pair = (p1["branch"], p2["branch"])
        b_conflict = branch_conflict.get(branch_pair) or branch_conflict.get((p2["branch"], p1["branch"]))
        if b_conflict:
            score = min(score, b_conflict)
            details.append(f"地支{''.join(branch_pair)}冲：地支相冲（取低值{score}）")
    
    # 五行分析
    stem_elements = {'甲':'木', '乙':'木', '丙':'火', '丁':'火', '戊':'土', '己':'土', '庚':'金', '辛':'金', '壬':'水', '癸':'水'}
    e1 = stem_elements.get(p1["stem"], "")
    e2 = stem_elements.get(p2["stem"], "")
    
    sheng_pairs = [('木','火'), ('火','土'), ('土','金'), ('金','水'), ('水','木')]
    ke_pairs = [('木','土'), ('火','金'), ('土','水'), ('金','木'), ('水','火')]
    
    wuxing_bonus = 0
    if (e1, e2) in sheng_pairs or (e2, e1) in sheng_pairs:
        wuxing_bonus = 5
        details.append(f"五行：{e1}生{e2}，有助力（+5）")
        score = min(100, score + wuxing_bonus)
    elif (e1, e2) in ke_pairs or (e2, e1) in ke_pairs:
        wuxing_bonus = -8
        details.append(f"五行：{e1}克{e2}，有阻力（-8）")
        score = max(30, score + wuxing_bonus)
    
    level = "★★★★★" if score >= 85 else "★★★★☆" if score >= 70 else "★★★☆☆" if score >= 55 else "★★☆☆☆" if score >= 40 else "★☆☆☆☆"
    
    advice = ""
    if score >= 85:
        advice = "【上等婚配】八字相合极佳，天赐良缘。婚姻幸福，财运亨通，子孙兴旺。"
    elif score >= 70:
        advice = "【中上婚配】八字配合良好婚姻稳定，相处和谐，财运平稳。"
    elif score >= 55:
        advice = "【中等婚配】八字配合一般，需要双方共同经营，注意沟通包容。"
    elif score >= 40:
        advice = "【中下婚配】八字配合欠佳，存在一定波折，需要磨合与化解。"
    else:
        advice = "【下等婚配】八字冲克较重，建议晚婚，婚后需注意化解，可考虑八字调和。"
    
    return {
        "type": "八字匹配",
        "bazi1": bazi1,
        "bazi2": bazi2,
        "parsed1": p1,
        "parsed2": p2,
        "element1": e1,
        "element2": e2,
        "match_score": score,
        "level": level,
        "analysis_details": details,
        "advice": advice
    }


def zodiac_match(sign1: str, sign2: str) -> Dict:
    """星座匹配分析"""
    # 星座日期范围
    signs = {
        '白羊座': (3, 21, 4, 19), '金牛座': (4, 20, 5, 20),
        '双子座': (5, 21, 6, 21), '巨蟹座': (6, 22, 7, 22),
        '狮子座': (7, 23, 8, 22), '处女座': (8, 23, 9, 22),
        '天秤座': (9, 23, 10, 23), '天蝎座': (10, 24, 11, 22),
        '射手座': (11, 23, 12, 21), '摩羯座': (12, 22, 1, 19),
        '水瓶座': (1, 20, 2, 18), '双鱼座': (2, 19, 3, 20),
    }
    
    # 匹配度表（简化版）
    compatibility = {
        ('白羊座', '狮子座'): 95, ('白羊座', '射手座'): 90, ('白羊座', '双子座'): 75,
        ('白羊座', '天秤座'): 50, ('白羊座', '巨蟹座'): 45, ('白羊座', '摩羯座'): 50,
        ('金牛座', '处女座'): 90, ('金牛座', '摩羯座'): 95, ('金牛座', '天蝎座'): 85,
        ('金牛座', '白羊座'): 65, ('金牛座', '射手座'): 45,
        ('双子座', '天秤座'): 90, ('双子座', '水瓶座'): 95, ('双子座', '白羊座'): 75,
        ('双子座', '射手座'): 80, ('双子座', '处女座'): 70,
        ('巨蟹座', '天蝎座'): 95, ('巨蟹座', '双鱼座'): 90, ('巨蟹座', '金牛座'): 85,
        ('狮子座', '白羊座'): 95, ('狮子座', '射手座'): 90, ('狮子座', '天秤座'): 75,
        ('处女座', '金牛座'): 90, ('处女座', '摩羯座'): 95, ('处女座', '处女座'): 80,
        ('天秤座', '双子座'): 90, ('天秤座', '水瓶座'): 95, ('天秤座', '狮子座'): 75,
        ('天蝎座', '巨蟹座'): 95, ('天蝎座', '双鱼座'): 90, ('天蝎座', '处女座'): 80,
        ('射手座', '白羊座'): 90, ('射手座', '狮子座'): 85, ('射手座', '双子座'): 75,
        ('摩羯座', '金牛座'): 95, ('摩羯座', '处女座'): 90, ('摩羯座', '天蝎座'): 85,
        ('水瓶座', '双子座'): 95, ('水瓶座', '天秤座'): 90, ('水瓶座', '射手座'): 75,
        ('双鱼座', '天蝎座'): 95, ('双鱼座', '巨蟹座'): 90, ('双鱼座', '双子座'): 55,
    }
    
    key = tuple(sorted([sign1, sign2]))
    score = compatibility.get(key, 50)
    
    advice = ""
    if score >= 90:
        advice = "完美契合！天生一对，默契十足。"
    elif score >= 75:
        advice = "非常般配，相处融洽，感情稳定。"
    elif score >= 55:
        advice = "中等配置，需要磨合，但可以互补。"
    else:
        advice = "挑战较大，需要双方共同努力克服差异。"
    
    return {
        "sign1": sign1,
        "sign2": sign2,
        "match_score": score,
        "level": "★★★★★" if score >= 90 else "★★★★☆" if score >= 75 else "★★★☆☆" if score >= 55 else "★★☆☆☆",
        "advice": advice
    }


def color_energy_analysis(color: str) -> Dict:
    """色彩能量分析"""
    # 颜色能量表
    color_data = {
        '红': {"energy": 9, "element": "火", "meaning": "热情、活力、勇气", "lucky": "努力奋进，行动力强", "avoid": "急躁冲动，需控情绪"},
        '橙': {"energy": 6, "element": "火/土", "meaning": "创造、社交、快乐", "lucky": "人际关系活跃，财运上升", "avoid": "过度消耗，需适度休息"},
        '黄': {"energy": 5, "element": "土", "meaning": "智慧、财富、自信", "lucky": "学业进步，财运亨通", "avoid": "优柔寡断，需果断行动"},
        '绿': {"energy": 8, "element": "木", "meaning": "平衡、生长、健康", "lucky": "事业平稳，健康良好", "avoid": "保守谨慎，宜创新突破"},
        '蓝': {"energy": 3, "element": "水", "meaning": "平静、沟通、智慧", "lucky": "思路清晰，贵人相助", "avoid": "过于保守，宜主动表达"},
        '紫': {"energy": 7, "element": "水/火", "meaning": "神秘、灵性、智慧", "lucky": "第六感强，适合学习", "avoid": "容易迷茫，需明确目标"},
        '白': {"energy": 6, "element": "金", "meaning": "纯洁、净化、正义", "lucky": "心想事成，人际关系好", "avoid": "过于追求完美，需包容"},
        '黑': {"energy": 2, "element": "水", "meaning": "神秘、力量、保护", "lucky": "事业心强，财运稳定", "avoid": "压抑情绪，需适当放松"},
        '灰': {"energy": 4, "element": "土", "meaning": "中立、沉静、脚踏实地", "lucky": "财运平稳，不宜冒险", "avoid": "缺乏热情，需增加活力"},
        '粉': {"energy": 6, "element": "火", "meaning": "浪漫、温柔、爱心", "lucky": "感情运佳，人缘好", "avoid": "过于依赖，需独立"},
        '金': {"energy": 8, "element": "金", "meaning": "财富、尊贵、成功", "lucky": "财运亨通，地位提升", "avoid": "过于功利，需保持谦逊"},
        '银': {"energy": 7, "element": "金", "meaning": "优雅、灵敏、直觉", "lucky": "思维敏捷，财运上升", "avoid": "敏感多疑，需坚定信念"},
    }
    
    # 中文颜色匹配
    color_lower = color.strip().lower()
    matched = None
    for c in color_data:
        if c in color_lower or color_lower in c:
            matched = c
            break
    
    if not matched:
        return {
            "color": color,
            "error": "未识别该颜色，请输入常见颜色如：红、橙、黄、绿、蓝、紫、白、黑、灰、粉、金、银"
        }
    
    data = color_data[matched]
    return {
        "color": matched,
        "input": color,
        "energy_number": data["energy"],
        "element": data["element"],
        "meaning": data["meaning"],
        "lucky_advice": data["lucky"],
        "avoid_advice": data["avoid"],
        "overall_score": data["energy"] * 10,
        "tip": f"你的幸运色是【{matched}】，五行属{data['element']}，能量值{data['energy']}/10。"
    }


# ============ CLI 入口 ============

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='数字能量测算')
    parser.add_argument('--phone', help='手机号码')
    parser.add_argument('--car', help='车牌号码')
    parser.add_argument('--name', help='姓名')
    parser.add_argument('--zodiac', nargs=2, metavar=('SIGN1', 'SIGN2'), help='星座匹配')
    parser.add_argument('--zodiac-match', nargs=2, metavar=('Z1', 'Z2'), help='生肖匹配，如：--zodiac-match 鼠 虎')
    parser.add_argument('--bazi-match', nargs=2, metavar=('B1', 'B2'), help='八字匹配，如：--bazi-match 甲子 乙丑')
    parser.add_argument('--color', help='色彩分析')
    parser.add_argument('--json', action='store_true', help='JSON输出')
    args = parser.parse_args()

    result = {}
    if args.phone:
        result = analyze_phone_number(args.phone)
    elif args.car:
        result = analyze_car_plate(args.car)
    elif args.name:
        result = analyze_name(args.name)
    elif args.zodiac:
        result = zodiac_match(args.zodiac[0], args.zodiac[1])
    elif args.zodiac_match:
        result = chinese_zodiac_match(args.zodiac_match[0], args.zodiac_match[1])
    elif args.bazi_match:
        result = bazi_match(args.bazi_match[0], args.bazi_match[1])
    elif args.color:
        result = color_energy_analysis(args.color)
    else:
        print("请指定分析类型：--phone / --car / --name / --zodiac / --zodiac-match / --bazi-match / --color")
        print("示例：")
        print("  python3 fortune.py --phone 13812345678")
        print("  python3 fortune.py --car 粤B12345")
        print("  python3 fortune.py --name 张三")
        print("  python3 fortune.py --zodiac 白羊座 天蝎座")
        print("  python3 fortune.py --zodiac-match 鼠 虎")
        print("  python3 fortune.py --bazi-match 甲子 乙丑")
        print("  python3 fortune.py --color 蓝色")
        sys.exit(1)

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print("\n" + "="*50)
        print("🔮 数字能量测算报告")
        print("="*50)
        
        if "error" in result:
            print(f"错误: {result['error']}")
        elif args.phone:
            print(f"\n📱 手机号码：{result['full_number']}")
            print(f"分析部位：{result['analyzed_part']} (后4位)")
            print(f"\n📊 五格能量分析：")
            for k, v in result['analysis'].items():
                print(f"  {k}: {v['name']} ({v['fortune']}) - {v['desc']}")
            print(f"\n⭐ 综合评分：{result['overall_score']}/100 ({result['overall_fortune']})")
        
        elif args.car:
            print(f"\n🚗 车牌号码：{result['full_plate']}")
            print(f"分析部位：{result['analyzed_part']}")
            print(f"\n📊 五格能量分析：")
            for k, v in result['analysis'].items():
                print(f"  {k}: {v['name']} ({v['fortune']}) - {v['desc']}")
            if 'letter_analysis' in result:
                la = result['letter_analysis']
                print(f"\n🔤 字母能量：{la['letters']} = {la['letter_sum']} → {la['letter_energy']}")
            print(f"\n⭐ 综合评分：{result['overall_score']}/100 ({result['overall_fortune']})")
        
        elif args.name:
            print(f"\n👤 姓名：{result['name']}")
            print(f"\n📊 五格数理：")
            for k, v in result['five_grids'].items():
                print(f"  {k}: {v['value']}画 ({v['fortune']}) - {v['meaning']}")
            print(f"\n三才配置：{result['san_cai']}")
            print(f"⭐ 综合评分：{result['overall_score']}/100 ({result['overall_fortune']})")
        
        elif args.zodiac:
            print(f"\n♈♉ 星座匹配：{result['sign1']} × {result['sign2']}")
            print(f"\n匹配度：{result['level']} ({result['match_score']}%)")
            print(f"\n💡 建议：{result['advice']}")
        
        elif args.zodiac_match:
            print(f"\n🐀🐯 生肖匹配：{result['zodiac1']} × {result['zodiac2']}")
            if result.get("same_zodiac"):
                print(f"\n同属相：{result['zodiac1']}")
            else:
                print(f"\n五行属性：{result['element1']} × {result['element2']}")
                if result.get("relation"):
                    print(f"关系类型：{result['relation']}")
            print(f"\n匹配度：{result['level']} ({result['match_score']}%)")
            print(f"\n💡 建议：{result['advice']}")
        
        elif args.bazi_match:
            print(f"\n🎴 八字匹配：{result['bazi1']} × {result['bazi2']}")
            print(f"\n解析结果：")
            print(f"  {result['parsed1']['raw']} → 天干：{result['parsed1']['stem']} | 地支：{result['parsed1']['branch']} | 五行：{result['element1']}")
            print(f"  {result['parsed2']['raw']} → 天干：{result['parsed2']['stem']} | 地支：{result['parsed2']['branch']} | 五行：{result['element2']}")
            if result.get('analysis_details'):
                print(f"\n📋 分析详情：")
                for d in result['analysis_details']:
                    print(f"  • {d}")
            print(f"\n匹配度：{result['level']} ({result['match_score']}%)")
            print(f"\n💡 建议：{result['advice']}")
        
        elif args.color:
            print(f"\n🎨 色彩分析：{result.get('input', '')}")
            print(f"对应颜色：{result['color']}")
            print(f"五行属性：{result['element']}")
            print(f"能量含义：{result['meaning']}")
            print(f"幸运提示：{result['lucky_advice']}")
            print(f"注意避免：{result['avoid_advice']}")
            print(f"\n💡 {result['tip']}")
        
        print("\n" + "="*50)
