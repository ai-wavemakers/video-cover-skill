# Video Cover Skill · 真人出镜视频封面设计 Skill

> **固定品牌，不固定模板** —— 荷气生财（荷妮）实战打磨的真人出镜口播 / 访谈视频封面设计 Agent Skill。
>
> 适配 **Claude Code / Codex / Antigravity / Cursor / OpenClaw** 等支持 `SKILL.md` 标准的 AI 助手。

---

## 为什么做这个 Skill？

用 AI 做短视频封面最常见的 4 个翻车点：
1. **换脸 / 塑料感 / 蜡黄肤色**：让生图模型整图重绘，结果人脸越画越不像本人。
2. **六张图长得一模一样**：嘴上说“出六版不同方案”，实际只是换个滤镜或调换红黄字位置。
3. **汉字缺笔画、擅改标题**：好不容易构图对了，结果标题少字错字，还得返工。
4. **为了套爆款模板丢了账号辨识度**：抄了别人蓝橙/黑绿配色，主页排在一起根本不像同一个博主。

**`video-cover-skill`** 把我们上百次真实口播与访谈封面制作踩出来的经验，沉淀成一套**可复现、可校验、不跑偏**的制作规程：
- **固定的识别层**：锁住你自己的品牌主色轴与标题字感（默认内置「荷气生财」红金/麦黄示范色轴，可一键替换为你自己的品牌色）。
- **真人在场，原脸保护**：严禁拿重绘脸冒充本人；优先分层制作与原像素合成，保持自然肤色。
- **六概念，而非六滤镜**：强制至少覆盖 4 种空间结构、3 种标题强调方式、3 种人物景别关系，做“缩略图排排看”去重。
- **局部修订模式**：说“只改标题/只换人/其他不动”时，以旧稿为不可变底图局部修正，不整图重画。
- **自带几何与近重复体检脚本**：交付前运行 `scripts/check_cover_set.py`，自动核查严格 `3:4` PNG 比例及不同候选图之间的视觉雷同度（dhash）。

---

## 快速安装

### 方式一：Skills CLI 一键安装（推荐）

```bash
npx skills add ai-wavemakers/video-cover-skill
```

### 方式二：Git 克隆到本地 Skills 目录

```bash
git clone https://github.com/ai-wavemakers/video-cover-skill.git
```

将文件夹放到你的 Agent 技能目录即可（如 `~/.agents/skills/video-cover-skill`、`~/.claude/skills/` 或 `~/.codex/skills/`）。

---

## 怎么用（大白话直接指挥 AI）

准备好 **① 本条视频逐字稿 + ② 定稿标题 + ③ 本人出镜截图（1–3 张）**，直接告诉你的 AI 助手：

> “用 `video-cover-skill` 帮我做这条口播视频的 3:4 封面，先出 6 个不同构图概念的独立成品。这是我的逐字稿和截图，我账号的品牌主色是 `#C5271A`（或替换成你自己的品牌色）。”

局部修改时直接说：

> “第 3 张构图很好，其他不动，只把标题第二行改成「……」，保持原脸和配色不变。”

---

## 仓库结构

```text
video-cover-skill/
├── SKILL.md                        # 核心规则与四步制作工作流（AI 自动读取）
├── references/
│   └── composition-axes.md         # 7 种画面构图变化轴与品牌色使用原则
├── scripts/
│   └── check_cover_set.py          # 成品 3:4 PNG 比例与近重复 dhash 自检脚本
├── assets/
│   └── README.md                   # 放入你自己的账号已认可封面参考图
├── README.md
└── LICENSE
```

### 自检脚本用法

```bash
pip install pillow
python3 scripts/check_cover_set.py cover1.png cover2.png cover3.png --expected 3
```

脚本会逐张校验：
- 是否为标准 PNG 且严格满足 `3:4` 宽高比；
- 计算整图与下半主体区域的 64-bit 差异哈希（dhash），若两张候选构图过于相似则自动发出 `REVIEW` 提醒。

---

## 适用场景

- 🎥 真人出镜的**知识口播、商业IP、企业创始人、人物访谈**竖版封面（小红书 / 视频号 / 抖音 3:4 封面）
- 🎨 需要建立**系列账号辨识度**、又不想每期套死同一张模板的个人 IP 与企业内容团队
- 🔍 审视既有封面网格的一致性与同质化问题

---

## 许可证

[MIT](LICENSE) · 出品：**荷气生财（[ai-wavemakers](https://github.com/ai-wavemakers)）**
