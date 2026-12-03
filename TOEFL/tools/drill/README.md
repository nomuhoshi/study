# 段落刷词（刷题网页）
- 页面：index.html（发布到 Artifact，附带 data.json，启用 db 记录正确率）
- 题库：build.py 读取 TOEFL/data/reading-log.json，凡同时有 text 和 own_meanings 的段落都会进题库，生成 data.json
- 更新题库：补完 own_meanings 后重跑 build.py（路径 SP 在脚本里改），再用 Artifact 重新发布 index.html 和 data.json
- 发布地址：https://claude.ai/artifact/8VsyJUNv6MtJvtESZCoq9G
