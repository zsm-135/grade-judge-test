def judge(score):
    if score >=90:
        return"优秀"
    elif score>=80:
        return"良好"
    else:
        return"不及格"
print(judge(85))
print(judge(70))
    