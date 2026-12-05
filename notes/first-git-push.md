# 第一次用 Git 把代码传到 GitHub

日期：2026-12-04（周五）
标签：Git、GitHub、pytest、软件测试入门

## 背景

我的方向是软件测试（目标测试开发）。规划里要求大二上建立 GitHub 账号，每周五至少提交一次代码。这是我第一次真正走完整个流程：从零注册账号、建仓库、写测试用例，到最后 push 成功。记录一下过程，也把踩过的坑写下来。

## 做了什么

1. 注册 GitHub 账号，新建公开仓库 `grade-judge-test`，勾选了 Add a README file。
2. 用 `git clone` 把仓库下载到电脑本地。
3. 写了两个文件：`grade.py`（成绩等级判断）和 `test_grade.py`（pytest 测试用例）。
4. 本地运行 `pytest`，6 个用例全部通过。
5. 依次执行 `git add .` → `git commit -m "..."` → `git push`，把代码传到 GitHub。

## 踩过的坑（重点）

**坑 1：Git 连不上 GitHub，报 `Connection was reset`**

浏览器能打开 GitHub，但 Git Bash 里 push 一直失败。原因是浏览器走了代理，Git Bash 没有。解决办法是告诉 Git 走同一个代理：

```bash
git config --global http.proxy http://127.0.0.1:7890
git config --global https.proxy http://127.0.0.1:7890
```

**坑 2：输命令时前面混进了乱码，命令没执行成功**

有一次粘贴命令，前面混进了 `A[200-` 这样的乱码，变成 `bash: ${E[]200-git}: command not found`。看起来输错了其实根本没执行。教训：命令报错时先看清楚整行内容，别以为设置生效了。

**坑 3：push 时弹出凭据管理器选择框**

第一次 push 会弹窗让你选 credential helper，选 `manager`（Git 凭据管理器），然后浏览器授权一次，以后就不用重复登录了。

## 我理解的 Git 三个动作

- `git add .`：把改动放进「待提交清单」（`.` 表示全部）
- `git commit -m "..."`：给当前状态拍一张快照存档，引号里写说明
- `git push`：把存档上传到 GitHub 服务器

## 收获

最大的感受是：报错不可怕，关键是看懂报错在说什么。`Connection was reset` 说的是网络没走代理，`command not found` 说的是命令根本没跑起来——每条报错都在告诉你方向。

## 下一步

按规划继续每周五提交，下次试试用 AI 辅助生成测试用例，然后自己审查、修正——这也是 2026 年测试岗位开始要求的「AI 赋能测试」能力。
