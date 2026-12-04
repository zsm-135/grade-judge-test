"""成绩判断程序的 pytest 测试用例"""
import pytest
from grade import judge


class TestJudge:
    """正常值、边界值、异常值三类测试"""

    def test_excellent(self):
        assert judge(95) == "优秀"
        assert judge(100) == "优秀"

    def test_good(self):
        assert judge(85) == "良好"
        assert judge(80) == "良好"  # 边界值：刚好 80

    def test_pass(self):
        assert judge(60) == "及格"  # 边界值：刚好 60

    def test_fail(self):
        assert judge(59) == "不及格"

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            judge("abc")

    def test_out_of_range(self):
        with pytest.raises(ValueError):
            judge(101)
        with pytest.raises(ValueError):
            judge(-1)
