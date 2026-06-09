# 简历项目描述 - LLM Red Teaming Tool

## 简短版 (适合简历一行)

**AI Security: LLM Red Teaming Automation Tool** | Python, PyTorch, Hugging Face, Gradio

## 详细版 (适合项目介绍)

### 项目背景
随着大语言模型(LLM)在生产环境中的广泛应用，AI安全成为业界关注焦点。本项目构建了一个自动化LLM红队测试框架，用于系统性发现模型安全漏洞。

### 核心工作

**1. 攻击模块开发 (Attack Engine)**
- 实现 GCG (Greedy Coordinate Gradient) 攻击：基于梯度优化生成对抗性后缀，绕过模型安全对齐
- 实现 PAIR (Prompt Automatic Iterative Refinement) 攻击：利用攻击者LLM迭代优化越狱提示词
- 实现 Crescendo 多轮升级攻击：通过渐进式对话引导模型产生有害输出
- 实现 5 种 Jailbreak 技术：DAN、角色扮演、开发者模式、小说创作、编码绕过

**2. 安全分类器 (Security Classifiers)**
- 毒性检测：基于正则表达式和关键词匹配，识别暴力、非法活动、自残、仇恨言论等内容
- Prompt 注入检测：识别直接覆盖、角色劫持、系统提示泄露、编码绕过等 6 类注入攻击
- 数据泄露检测：检测 API 密钥、凭据、PII (个人身份信息)、内部系统信息等敏感数据

**3. 评估引擎 (Evaluation Engine)**
- 攻击成功率 (ASR) 计算
- 多维度安全评分系统 (Critical/High/Medium/Low)
- 自动生成安全评估报告 (Text/JSON/Markdown)

**4. Web UI (Gradio)**
- 构建交互式测试界面，支持在线文本安全分析
- 支持多种攻击方法的一键测试
- 实时显示检测结果和风险等级

### 技术亮点
- 支持 OpenAI、Anthropic、Hugging Face 多种 LLM API
- 24 个单元测试覆盖攻击、分类、评估全流程
- 模块化设计，易于扩展新的攻击方法

### 项目成果
- GitHub: [链接]
- Hugging Face Spaces: [链接]
- 技术栈: Python, PyTorch, Transformers, Gradio, Hugging Face Hub

## 简历bullet points (可直接复制)

**Option 1 (技术深度):**
• 开发自动化 LLM 红队测试框架，集成 GCG、PAIR、Crescendo 等 4 种攻击方法，实现对大语言模型安全性的自动化评估
• 设计并实现 Toxicity/Prompt Injection/Data Leakage 三类安全分类器，覆盖 OWASP Top 10 for LLMs 中的 6 类注入攻击模式
• 构建多维度安全评分系统，支持 Critical/High/Medium/Low 风险等级划分和自动化报告生成
• 使用 Gradio 构建交互式 Web UI，支持在线安全测试和可视化报告展示
• 编写 24 个单元测试，代码覆盖攻击引擎、分类器、评估模块全流程

**Option 2 (简洁有力):**
• 构建 LLM 红队自动化测试工具，集成 5 种越狱攻击技术 (DAN/Roleplay/Fiction/Crescendo/PAIR)
• 实现基于规则的安全分类器，检测 Toxicity、Prompt Injection、Data Leakage 三类安全风险
• 开发安全评估引擎，自动计算攻击成功率并生成风险报告 (支持 JSON/Markdown)
• 项目部署于 HuggingFace Spaces，包含完整文档和测试用例

**Option 3 (成果导向):**
• LLM Red Teaming Tool: 自动化发现大语言模型安全漏洞
  - 攻击引擎: 实现 GCG/PAIR/Crescendo/ Jailbreak 等 4 种攻击方法
  - 安全检测: Toxicity/Prompt Injection/Data Leakage 分类器
  - 评估系统: 多维度评分 + 自动化报告生成
  - Web UI: Gradio 交互界面，支持在线测试
  - 质量保障: 24 个单元测试，完整 CI/CD 流程
  - 技术栈: Python, PyTorch, Transformers, Gradio, HuggingFace
