# 招投标知识库 · RAG 问答（静态演示）

A static demo of a RAG question-answering system over tender/bidding documents. Built with LlamaIndex + ChromaDB + an LLM, deployed as a single self-contained HTML page on GitHub Pages.

> **面向面试官**：这是一个可直接在浏览器打开的 RAG 问答演示。没有任何后端和 API Key，内置 19 条问答与 57 份文档清单，可切换「LLM 生成答案 / 仅看检索片段」两种模式，用于展示检索召回、引用溯源与相似度排序的实现效果。

## Live demo

https://3432926599-cyber.github.io/rag-online-demo/

## What it shows · 演示要点

| 能力 | 在演示里怎么看 |
|------|--------------|
| **检索召回** | 提问后关闭「LLM 生成」开关，直接看命中的文档片段与相似度分数 |
| **引用溯源** | 每条答案附带来源文件名、原文片段与相似度（score），可核对答案依据 |
| **拒答边界** | 问资料里没有的问题，明确回答「无法回答」，不编造 |
| **清单类问题** | 问「有哪些招标项目」，走专门的清单匹配分支 |
| **演示问题快捷入口** | 首屏输入框下方与对话页输入栏上方均内置 5 个示例问题，点击即填入输入框，回车即可发送；覆盖精确查询、统计、条件筛选、清单盘点与拒答边界 |

## Data & privacy · 数据说明

- 页面内置的问答、文档片段与单位名称**全部为虚构演示数据**，不含任何真实企业、联系人、电话、账号或项目编号。
- 数据经过 `sanitize.py` 系统性脱敏生成，映射规则保留原始数据的结构与格式，仅替换实体与号码，确保演示真实感的同时不泄露任何真实信息。
- 无后端、无 API Key、无网络请求；上传 / 删除 / 预览等写操作在静态演示模式下会明确提示「演示模式」。

## Build · 本地重建

```bash
# 1) 从原始抓取数据生成脱敏数据
python sanitize.py          # demo_data.json -> demo_data_sanitized.json

# 2) 把脱敏数据注入模板，生成单文件 index.html
python build.py             # -> index.html

# 3) 直接双击 index.html 打开，或推送到 GitHub Pages
```

`build.py` 会校验注入锚点数量，模板结构变动时会主动报错，避免生成破损页面。

## Tech stack · 技术栈

- 检索：LlamaIndex + ChromaDB（向量库）
- 生成：兼容 OpenAI 接口的 LLM（演示页关闭）
- 前端：单文件 HTML / CSS / 原生 JS，零外部依赖
- 部署：GitHub Pages

## Notes · 关于真实项目的说明

本演示对应真实业务场景中的「招投标知识库 RAG 问答系统」——在企业内网完成从文档解析、向量化、检索问答到内网交付的完整闭环。受数据合规要求限制，公开展示版本使用虚构数据，仅演示技术实现与交互形态。面试中可进一步沟通：文档解析策略、分块与召回优化、相似度阈值与拒答机制、内网数据不出域的部署方案。

## Author

[3432926599-cyber](https://github.com/3432926599-cyber)
