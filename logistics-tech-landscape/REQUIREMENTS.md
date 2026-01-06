# 物流行业技术全景动态可视化平台 (Logistics Tech Dynamic Landscape) - 需求与技术方案 (v2 - Obsidian 集成版)

## 1. 项目背景与目标 (Context & Goals)

### 1.1 背景
*   **现有基础**: 用户目前使用 **Obsidian** 构建个人知识库，存储了大量关于物流技术、公司和产品的详细信息。
*   **当前痛点**: 知识库内容丰富但缺乏宏观视角。需要一个轻量级的 Landscape/Kanban 可视化层，用于概览和分类管理。
*   **核心需求**: 
    *   **保持宏观**: Landscape 不需要存储详细内容，只做“索引”和“状态管理”。
    *   **链接关联**: 点击 Landscape 上的卡片，直接跳转到 Obsidian 中的对应笔记（`obsidian://` 协议）。
    *   **AI 驱动**: AI 负责扫描 Obsidian 知识库，自动提取元数据（Meta Data），生成或更新 Landscape。

### 1.2 目标
构建一个 **"Obsidian-First"** 的动态可视化面板。
*   **轻量化**: 数据源直接来源于 Obsidian 笔记的 Frontmatter (YAML 头)。
*   **自动化**: 脚本/插件自动读取笔记，生成可视化所需的 JSON。
*   **可交互**: 在 Web 界面或 Obsidian Canvas 中进行 Kanban 式的拖拽和筛选。

---

## 2. 核心工作流 (Core Workflow)

### 2.1 数据源：Obsidian 笔记
每一项技术方案对应 Obsidian 中的一个 Markdown 文件。
关键在于规范化 **Frontmatter (YAML)**，例如：
```yaml
---
type: technology
name: 自主移动机器人 (AMR)
category: 仓储自动化
status: mature  # 对应 Kanban 的列
tags: [机器人, SLAM]
---
```

### 2.2 处理层：AI Scanner & Generator
*   **扫描 (Scan)**: Python/JS 脚本遍历 Obsidian 指定文件夹。
*   **提取 (Extract)**: 读取 YAML Frontmatter。
*   **AI 增强 (Enrich)**: 如果 Frontmatter 缺失，AI 分析正文内容，自动补全分类和状态标签（需人工确认）。
*   **输出 (Output)**: 生成 `landscape-data.json`，供前端渲染。

### 2.3 展现层：Dynamic Landscape
*   **Web App**: 一个简单的静态页面，读取 `landscape-data.json`。
*   **交互**:
    *   **Kanban**: 按 `status` 分列（如：Inbox -> Analyzing -> PoC -> Adopted）。
    *   **Group**: 按 `category` 分组。
    *   **Link**: 点击卡片调用 `obsidian://open?vault=xxx&file=xxx` 打开本地笔记。

---

## 3. 技术方案调整 (Technical Architecture v2)

### 3.1 架构：Local-First
*   **存储**: 本地文件系统 (Obsidian Vault)。
*   **引擎**: Python 脚本 或 Obsidian 插件 (Dataview/Kanban)。
*   **前端**: 简单的 React/Vue 单页应用，或者直接利用 Obsidian Canvas/Dataview 渲染。

### 3.2 推荐路径 (逐步迭代)

#### Phase 1: 脚本生成器 (The Script Approach)
1.  **输入**: 指向你的 Obsidian 笔记文件夹。
2.  **处理**: Python 脚本扫描所有带 `type: technology` 的笔记。
3.  **输出**: 生成一个 HTML 文件（包含 ECharts 或简单 Kanban），直接在浏览器打开。
4.  **AI**: 编写 Prompt，让 AI 帮你整理笔记的 Frontmatter。

#### Phase 2: 双向同步 (The Sync Approach)
*   在网页端拖拽 Kanban 卡片改变状态（如从“关注”拖到“已落地”），脚本自动回写修改 Obsidian 笔记的 YAML 属性。

---

## 4. 运维与更新
*   **日常**: 你继续在 Obsidian 里写笔记，记得打上标签。
*   **更新**: 运行脚本（或通过快捷指令），Landscape 自动刷新。
*   **AI 协作**: 当你把一篇杂乱的会议记录丢进 Obsidian，呼叫 AI：“帮我提取里面的技术点，建立新笔记，并按格式填充 Frontmatter”，Landscape 随之更新。

