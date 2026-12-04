# 「段落刷词」应用交接说明（给另一个 AI）

## 这是什么
托福阅读背词网页。用户（许彬彬）读托福阅读时，把不认识的词高亮并写下中文释义，存进 `TOEFL/data/reading-log.json`。这个网页用这些记录出选择题，复习"读过的段落里的生词"。

## 形态与部署
- 单个 HTML 文件 `TOEFL/tools/drill/index.html`（原生 JS/CSS，无框架），题库 JSON 内联在 `<script type="application/json" id="drill-data">` 里。
- 发布为 claude.ai 的 Artifact（私有，声明 capability `db`）。必须内联数据：artifact 查看器里相对路径 `fetch('data.json')` 会失败。
- 云数据库不可用时（`claude.use('db')` 返回 null）自动退回 localStorage（键 `drill-v1`）。
- 在 iPad 等窄屏使用：窄屏下题目面板在原文下方，不能做成悬浮遮挡原文。

## 数据流水线
1. `TOEFL/tools/drill/build.py`（在仓库根目录运行，`PYTHONPATH=TOEFL/tools/drill`）：读取 `reading-log.json`，只收「同时有段落原文 `text` 和用户释义 `own_meanings`」的段落。
2. 解析 `own_meanings`：按 `;`/`；` 拆分，处理括号备注、箭头、`【…】`、"应为/应记/应写/更准确"的订正；跳过以 `-` 开头/结尾的词缀；`OVR` 字典覆盖已知错释义；`ALIAS` 处理别名；用带后缀容错的正则在原文里定位词，得到 `spans`。
3. `ipa.py`：CMU 发音词典 → 美式 IPA（`pip install cmudict`），词典缺的词在 `MANUAL` 里手写；写入每题 `i` 字段。
4. 输出 `data.json`，再把它内联进 `index.html`。
- 题目结构：`{p 段落, s 词/短语, m 正确中文释义, o 其它备选释义, n 备注, d 记录日期, i 音标, spans 原文位置}`；段落：`{id, text, first, count}`。
- 当前 24 段、483 题。缺原文或缺释义的段落不进题库，清单见 `TOEFL/data/missing-list.md`。

## 功能（用户逐条提出的需求）
- 随机抽一段（权重见下），在原文里高亮她记过的词；右侧（窄屏在下方）给 4 个中文选项 + "不认识"，键盘 1–5 选，←上一题，→/Enter 下一题；选完**不自动跳题**；"不认识"计为错误。
- 单词右边显示美式音标。
- 模式：每段 4 词（默认）/ 每段 8 词 / 整段全考 / 混合 10 题（来自不同段落，每段 ≤2）；范围可选 全部/2021/2020；显示整段或只显示一句。
- 统计：今日/累计 已选词数与正确率；薄弱词列表；"见面时长排行榜"。
- 抽题权重：`(floor(距上次接触天数)+1)^2`；"接触"= max(该词所在段落的阅读记录日期, 最近一次做题时间)，越久没见越容易被抽到。

## 云端数据（db）
- 集合 `drill`：文档 id `w_<段落>_<词>` 的 slug；字段 `p, s, r(对), w(错), streak, last, u(不认识次数)`。
- 集合 `days`：id `YYYY_MM_DD`（以凌晨 6 点为日界），字段 `r, w`。
- 坑：db 快照对象是冻结的，必须先 `Object.assign({}, d.data())` 克隆再自增，否则计数静默失败；用 `onSnapshot` 做实时同步，合并时保留 r+w 较大者；同一文档的写入要串行。

## 开发/测试
- 用 Playwright（chromium）以 `file://` 打开带内联数据的 index.html 做流程测试（后台起 http.server 在沙箱里会被拒）。
- 改题库：改 reading-log.json → 运行 build.py → 把 data.json 重新内联进 index.html → 重新发布同一个 Artifact。
- 不用代码画示意图；用户的中文、英文表达偏好见 `TOEFL/system-prompt.md`。

## 已知限制 / 待办
- 2020 套的段落原文大多没存，所以题库只有 24 段；用户在慢慢补（见 missing-list.md）。
- 修复前的做题计数少记，无法恢复。
- 音标是词典自动转换，个别罕见词的重音可能与词典不同。
