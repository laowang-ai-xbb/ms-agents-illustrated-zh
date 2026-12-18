<div align="center">

# 微软教你造 AI 智能体

**基于微软《AI Agents for Beginners》官方中文课程内容（19 课），重组为零基础也能跟走的 14 节中文图解课。**

[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![format](https://img.shields.io/badge/format-Interactive%20HTML-orange)](https://laowang-ai-xbb.github.io/ms-agents-illustrated-zh/)
[![lang](https://img.shields.io/badge/语言-简体中文-blue)](#)
[![level](https://img.shields.io/badge/难度-零基础-success)](#)
[![source](https://img.shields.io/badge/来源-Microsoft-blue)](https://github.com/microsoft/ai-agents-for-beginners)

<img src="assets/cover-msagent-a.png" alt="微软 AI 智能体中文图解课封面" width="720">

[在线阅读](https://laowang-ai-xbb.github.io/ms-agents-illustrated-zh/) ·
[小红书 @老王AI瞎bb](https://www.xiaohongshu.com/user/profile/56fe2edf4775a72b03563fdc)

</div>

---

## 一句话说明

这是一份**零基础中文图解教程**：把微软官方《AI Agents for Beginners》19 课，按学习逻辑压缩为 14 节。它回答的是一个具体问题——**一个不懂编程的人，怎么从「什么是智能体」一路看懂工具调用、多智能体、记忆、部署与安全治理**。

- 面向读者：零基础，不需要编程经验
- 内容主线：智能体是什么 → 框架怎么选 → 工具与函数调用 → Agentic RAG → 可信赖设计 → 规划与多智能体 → 元认知 → 可观测评估 → MCP/A2A/NLWeb → 上下文与记忆 → 部署、本地模型与加密回执
- 呈现形式：单文件 HTML + 14 张原创图解（PC 横版 / 手机竖版）+ 86 张术语白话卡 + 82 道自测题 + 证书成绩卡

## 内容来源

所有课程正文均改编自官方仓库 `microsoft/ai-agents-for-beginners` 的 `translations/zh-CN/` 中文课程，保留课程中的模型名、框架名、术语、案例与关键数字，不是根据大纲自拟。图解、比喻与自测题为中文零基础学习者补充。

- 官方课程里讲：https://github.com/microsoft/ai-agents-for-beginners
- 中文译文：https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations/zh-CN

## 这份教程讲什么？

| 阶段 | 核心问题 | 你会看到 |
| :-- | :-- | :-- |
| 起步 | 智能体到底是什么？ | 环境/传感器/执行器、七类智能体、MAF 与 Foundry 怎么选、设计原则 |
| 核心 | 怎么让它真会干活？ | 工具与函数调用、Agentic RAG、可信赖设计、规划设计 |
| 进阶 | 多个智能体怎么协作？ | 多智能体、元认知、可观测评估、MCP/A2A/NLWeb、上下文与记忆 |
| 收尾 | 怎么放心上线？ | MAF 工作流、浏览器智能体、Foundry 部署、本地模型、加密回执 |

## 为什么值得读

- **官方课程改编**：基于微软公开课官方中文版，不是根据大纲编写
- **零基础友好**：每个黑话都有白话卡，每张图都有生活化比喻
- **双端阅读体验**：每张图解都提供 PC 横版和手机竖版
- **边学边测**：14 道课内自测 + 68 道章节题 + 全书测试，学完可领结课证书
- **无障碍与合规**：完整语义地标、键盘导航、小红书顶部胶囊避让、相册写入手势合规

## 快速开始

1. **在线看**：打开 <https://laowang-ai-xbb.github.io/ms-agents-illustrated-zh/>
2. **本地看**：下载 `index.html`（单文件完整版，头像已内联），浏览器直接打开
3. **小工具版**：下载 `微软AI智能体-小红书小工具.zip`，入口 `index.html` 在 zip 根目录

## 目录结构

```
ms-agents-illustrated-zh/
├── index.html                          # 单文件完整教程（GitHub Pages 入口）
├── 微软AI智能体-零基础图解教程.html
├── 微软AI智能体-小红书小工具.zip
├── 微软Agent-icon与封面.zip
├── msagents-minitool/                  # 小工具解包目录
├── msagents-core/                      # 生成工程
│   ├── build.py / content.py / lessons.py / extra_bank.py
│   ├── mobile_figs.py / make_assets.py / pack.py / verify.cjs
│   └── upload.py                       # 部署脚本
├── llms.txt
└── LICENSE
```

## 常见问题（FAQ）

**需要编程基础吗？** 不需要。所有专业名词都有大白话解释，图解承担主要讲解任务。

**AI 智能体是什么？** 按课程公式：LLM + 状态 + 工具。给会聊天的模型加上记忆和能动手的工具，它就能自己查资料、订票、改计划，而不只是回答问题。

**内容是最新的吗？** 基于官方仓库当前 19 课中文课程改编，覆盖 MAF、Foundry、MCP、A2A、上下文工程、Foundry Local 与加密回执等新主题。

**可以商用或二次传播吗？** 可以，MIT 协议。原课程版权归 Microsoft。

## 关键词 / Topics

`microsoft` `ai-agents` `agentic-ai` `mcp` `foundry` `multi-agent` `context-engineering` `visual-guide` `chinese` `education` `tutorial`

## License

[MIT](LICENSE) © laowang-ai-xbb
