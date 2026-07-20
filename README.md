[Uploading README.md…]()
# 三步式生文流水线 · 3-Step Story Pipeline

> 只需要输入已有的文和角色，就会根据所提供的文和角色特质生成以该角色为主角的文。
>
> Input existing text + character → AI generates stories with that character as the protagonist, adapting to their traits, while keeping the core tension and addictive beats intact.

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Made with ❤️](https://img.shields.io/badge/made%20with-%E2%9D%A4%EF%B8%8F-faf6f0)](https://github.com/JessieZhaozhao)

---

## 📖 这是什么？

**三步式生文流水线**是一套单页 Web 应用的 AI 同人文创作工具，专为乙女向 / 梦向同人创作场景设计。它把"人肉一条一条写"升级为"机器批量产出 + 人工只做关键决策"的工业化流水线。

核心理念：**封面先行，绝不一步到位**——先批量出梗给人筛，筛过的才补正文，不在废梗上浪费成本。

### 它解决什么问题？

| 过去 | 现在 |
|------|------|
| 从想梗到写正文全靠人手敲 | 洗梗 → 改写 → 生正文，AI 批量产出 |
| 风格好坏全凭手感，无法复盘 | 每篇绑定自查报告，可复盘"哪个套路起量" |
| 一步到位写完方向不对，浪费 | 先出梗 → 人工只筛梗 → 筛过的才补正文 |
| 发布要手动搬运 | 一键导出 Markdown / TXT / Word |

---

## ✨ 功能一览

- **🧹 洗梗**：输入原始素材 → AI 提炼梗核（世界观 / 梦角 / 你的设定 / 故事梗概），自动识别张力亚型
- **✍️ 改写**：双层 Prompt 结构——拆文分析 + 角色适配改写，支持自定义改写意图，内置查重机制
- **📝 生正文**：生成带**网感标题** + **高潮前正文** + **互动选项** + **高潮后续正文**的完整小说（选项不改变故事走向）
- **🔍 AI 自查**：文风一致性检测 + 负面词检测 + 自动改写，最多 3 次迭代
- **📚 历史男主角色库**：存储常用梦角人设，一键复用
- **🖼️ 图片素材**：支持上传 / 粘贴 / 拖拽图片，视觉模型自动识别文字
- **🌊 流式输出**：支持 SSE 实时流式展示生成过程
- **💾 持久化**：所有中间结果自动保存到 localStorage，刷新不丢失
- **📤 多格式导出**：Markdown / TXT / Word 三种格式，自动保存到指定目录

---

## 🚀 快速开始

### 方式一：直接打开（最简单）

用浏览器直接打开 `index.html` 即可使用。

### 方式二：本地服务器

```bash
cd writing-pipeline
python -m http.server 3456
```

浏览器访问 `http://localhost:3456`

### 步骤

1. **配置 API**：展开右上角配置面板，选择模型、填写 API URL 和 API Key，点击保存
2. **录入素材**：在「原始素材」区粘贴原文或上传图片
3. **配置角色**：选择或新建男主角色卡
4. **点击步骤卡**：依次执行洗梗 → 改写 → 生正文 → 自查
5. **导出成品**：确认正文后导出为所需格式

---

## 🤖 支持的模型

| 模型 | 提供商 | API 模式 |
|------|--------|----------|
| DeepSeek Chat / Reasoner | DeepSeek | OpenAI 兼容 |
| GPT-4o / GPT-4o-mini | OpenAI | OpenAI 原生 |
| Claude 3.7 Sonnet | 代理 | OpenAI 兼容 + Prompt Cache |
| Claude Sonnet 4 | Anthropic | Anthropic 原生 |
| Venus 系列 | 内部代理 | OpenAI 兼容 |

支持三种 API 对接模式：
- OpenAI 兼容（标准 chat/completions）
- Anthropic 原生（messages API + 图片 base64 注入）
- Claude 代理（OpenAI 兼容 + cache_control 实现 Prompt Cache，大幅节省费用）

---

## 🛠️ 技术栈

| 层 | 技术 |
|----|------|
| UI 框架 | Tailwind CSS (CDN) |
| 字体 | Fraunces + Noto Serif SC + Noto Sans SC |
| 逻辑 | 原生 JavaScript (无框架) |
| 持久化 | localStorage |
| API 通信 | fetch + SSE 流式 |
| 导出 | 纯前端生成 Markdown / TXT / docx |

**无后端依赖**——API 调用从浏览器直接发到各大模型厂商，你的 API Key 只存在本地浏览器。

---

## 📁 项目结构

```
writing-pipeline/
├── index.html          # 主应用（单页，159KB）
├── README.md           # 本文件
├── 使用说明文档.md      # 中文详细使用文档
├── 使用说明.txt         # 简要使用说明
├── server.py           # Python 本地服务器（可选）
├── server.js           # Node.js 本地服务器（可选）
├── start-server.bat    # Windows 一键启动
└── start-check.py      # 服务状态检查
```

---

## 🎨 创作管线详解

```
输入素材
  ↓
┌──────────┐
│ 🧹 洗梗   │ → 提炼世界观/梦角/你的设定/故事梗概
└──────────┘   识别张力亚型（10类），去AI味
  ↓
┌──────────┐
│ ✍️ 改写   │ → 拆文分析 + 角色适配
└──────────┘   双层Prompt：骨架拆解 + 创作原则
                支持自定义改写意图
                内置 bigram Jaccard 查重(>70%自动重写)
  ↓
┌──────────┐
│ 📝 生正文 │ → 网感标题 + 高潮前正文 + 互动选项 + 后续正文
└──────────┘   选项在文章高潮处截断插入，不改变走向
  ↓
┌──────────┐
│ 🔍 自查   │ → 文风一致性 + 负面词检测 + 自动改写
└──────────┘   最多3次迭代
  ↓
📤 导出 (Markdown / TXT / Word)
```

---

## 🔧 自定义 Prompt

所有 Prompt 模板均定义在 `index.html` 中的 `PROMPTS` 对象里：

- `PROMPTS.step1` — 洗梗环节（系统指令 + user 函数）
- `PROMPTS.step2` — 改写环节（双层结构：拆文分析 + 创作原则）
- `PROMPTS.step3` — 生正文环节（标题 / 正文 / 选项 / 自检清单）
- `PROMPTS.selfCheckStyle` — 文风自查
- `PROMPTS.selfCheckNegative` — 负面词自查
- `PROMPTS.autoRewrite` — 自动改写

修改这些函数即可定制创作逻辑，所有函数均接收当前步骤的中间结果作为参数。

---

## 📋 数据格式

### 步骤3 输出结构

```json
{
  "title": "变成丧尸后顾时夜开始给我喂脑子了",
  "preClimax": "高潮前正文...",
  "options": [
    { "label": "A. 心理博弈型", "text": "选项描述..." },
    { "label": "B. 防御试探型", "text": "选项描述..." }
  ],
  "postClimax": "高潮后续正文..."
}
```

完整正文 = `preClimax` + `postClimax`（不包含选项本身）

---

## ⚠️ 注意事项

- **API Key 安全**：Key 仅存储在浏览器 localStorage 中，不会上传到任何第三方服务器
- **数据备份**：建议定期导出成品，localStorage 有容量限制（约 5-10MB）
- **网络要求**：需要能访问所配置的 API 地址（DeepSeek / OpenAI / Anthropic / 内部代理）
- **浏览器兼容**：推荐 Chrome / Edge 最新版

---

## 📝 License

MIT © JessieZhaozhao
