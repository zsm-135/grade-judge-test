# grade-judge-test

成绩判断程序的 pytest 测试练习 —— 我的第一个 GitHub 项目。

## 项目说明

- `grade.py`：成绩等级判断函数，输入 0-100 的分数，返回「优秀 / 良好 / 中等 / 及格 / 不及格」
- `test_grade.py`：pytest 测试用例，覆盖正常值、边界值和异常输入

## 如何运行

```bash
pip install pytest
pytest
```

预期结果：`6 passed`

## 测试用例设计

| 用例 | 覆盖点 |
|---|---|
| `test_excellent` | 95 分、100 分（边界） |
| `test_good` | 85 分、80 分（边界） |
| `test_pass` | 60 分（边界） |
| `test_fail` | 59 分（边界） |
| `test_invalid_type` | 输入字符串，应抛 TypeError |
| `test_out_of_range` | 101、-1，应抛 ValueError |

## 技术笔记

- [第一次用 Git 把代码传到 GitHub](notes/first-git-push.md)
