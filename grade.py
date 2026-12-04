"""成绩等级判断程序 - 测试练习用"""


def judge(score):
    """根据分数返回等级：90+优秀，80+良好，70+中等，60+及格，其余不及格"""
    if not isinstance(score, (int, float)):
        raise TypeError("分数必须是数字")
    if score < 0 or score > 100:
        raise ValueError("分数必须在 0 到 100 之间")

    if score >= 90:
        return "优秀"
    elif score >= 80:
        return "良好"
    elif score >= 70:
        return "中等"
    elif score >= 60:
        return "及格"
    else:
        return "不及格"
