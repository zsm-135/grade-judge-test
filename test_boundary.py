"""边界值测试：刚好差一分到下一个等级的情况"""
from grade import judge


def test_boundary_89():
    assert judge(89) == "良好"  # 89 差一分到优秀，应是良好


def test_boundary_79():
    assert judge(79) == "中等"  # 79 差一分到良好，应是中等
