# 段落刷词（刷题网页）
- 页面：index.html（题库 data.json 已内嵌在 id=drill-data 的 script 里；发布到 Artifact，启用 db 记录正确率）
- 题库：build.py 读取 TOEFL/data/reading-log.json，凡同时有 text 和 own_meanings 的段落都会进题库，生成 data.json
- 更新题库：补完 own_meanings 后重跑 build.py 得到新的 data.json，把它替换进 index.html 的 drill-data（< 要写成 \u003c），再用 Artifact 重新发布 index.html
- 发布地址：https://claude.ai/artifact/8VsyJUNv6MtJvtESZCoq9G

## 2026-12-04 调整
- 默认「每段 4 词」：随机抽一段（按距上次接触时间加权），考该段 4 个词；「混合 10 题」保留为可选模式。
- 新增「显示整段 / 只显示一句」切换；窄屏下题目面板排在原文下方，不再遮挡原文。
- 没有原文或没有释义的段落不进题库，清单见 `TOEFL/data/missing-list.md`。
- 单词右侧显示美式音标：`ipa.py`（CMU 词典转 IPA，缺词在 MANUAL 手写；需 `pip install cmudict`），`build.py` 写入每题的 `i` 字段。
