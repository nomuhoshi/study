# 段落刷词（刷题网页）
- 页面：index.html（题库 data.json 已内嵌在 id=drill-data 的 script 里；发布到 Artifact，启用 db 记录正确率）
- 题库：build.py 读取 TOEFL/data/reading-log.json，凡同时有 text 和 own_meanings 的段落都会进题库，生成 data.json
- 更新题库：补完 own_meanings 后重跑 build.py 得到新的 data.json，把它替换进 index.html 的 drill-data（< 要写成 \u003c），再用 Artifact 重新发布 index.html
- 发布地址：https://claude.ai/artifact/8VsyJUNv6MtJvtESZCoq9G
