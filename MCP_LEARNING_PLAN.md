# MCP 学习计划（面向 Claude Code CLI，从原理到实战）

## 1. 学习目标

本计划的目标是用一套循序渐进的方式，系统掌握在 `Claude Code CLI` 中使用 MCP（Model Context Protocol）的：

- 基本概念
- 协议原理
- 通信机制
- 工具调用模式
- Skills 的作用与组织方式
- 实际开发方法
- 调试与排错思路
- 在真实项目中的落地方式

最终希望你能达到以下结果：

- 能清楚说明 MCP 是什么、解决了什么问题
- 能清楚说明在 `Claude Code CLI` 中，MCP 和 Skill 分别承担什么职责
- 能看懂一个 MCP Client 和 MCP Server 的交互过程
- 能理解 Skill、Tool、Server 之间分别负责什么
- 能独立搭建并运行一个简单的 MCP Server
- 能把本地工具、脚本或业务能力封装成 MCP 能力
- 能在自己的项目中设计一套可维护的 MCP 接入方案

## 2. 学习方式

学习分成 4 个阶段，每个阶段都包含：

- 理论理解
- 示例拆解
- 动手练习
- 代码生成
- 过程记录（写入 Markdown）

建议采用下面的节奏：

- 每天 1 到 2 小时
- 每个阶段完成后做一次总结
- 每次动手实验后，把过程、命令、问题、结论记录到对应 md 文档
- 每个阶段至少产出一段可运行代码或可执行配置

代码学习原则：

- 不只看概念，每一阶段都要有对应代码产物
- 先写最小可运行版本，再逐步补充能力
- 每段代码都要配套说明：输入、输出、执行方式、预期结果
- 学习文档中必须保留关键代码片段和调试记录
- 把 Skill 当作“学习脚手架”和“能力组织单元”来理解，而不是把它和 MCP 协议混为一谈
- 所有示例默认以 `Claude Code CLI` 为使用环境来理解和设计

## 2.1 学习场景限定：Claude Code CLI

为了避免你后面学到一半出现概念漂移，这份计划统一限定在 `Claude Code CLI` 语境下。

也就是说，后续提到的内容默认是：

- MCP：指 `Claude Code CLI` 如何对接外部 MCP Server
- Skill：指 `Claude Code CLI` 中用于复用工作流、文档和脚本的能力包
- Tool：指通过 MCP Server 暴露给 `Claude Code CLI` 使用的具体能力

这很重要，因为同样是 “Skill” 或 “Tool”，在不同产品里含义和落地方式可能不完全一样。

## 3. 阶段总览

### 阶段一：建立整体认知（1 到 2 天）

目标：先理解 MCP 在 `Claude Code CLI` 中的定位，同时用最小代码示例建立感性认识。

学习内容：

- MCP 的定义与用途
- `Claude Code CLI` 中 MCP 的使用位置
- MCP 与传统 API、插件、函数调用的关系
- Skill 的定义与作用
- MCP 中的核心角色
- 为什么大模型需要 MCP 这类协议
- MCP 的典型应用场景

重点问题：

- MCP 解决的核心痛点是什么？
- 为什么在 `Claude Code CLI` 中需要同时理解 MCP 和 Skill？
- 为什么不直接让模型调用任意脚本？
- Skill 和 MCP Tool 有什么区别？
- Client、Server、Tool、Resource、Prompt 分别扮演什么角色？

本阶段产出：

- 一份“我理解的 MCP 是什么”总结
- 一份“Skill / Tool / MCP 的关系说明”
- 一张 MCP 交互流程图（文字版也可以）
- 一份最小消息示例（例如 JSON-RPC 请求/响应样例）
- 一段演示“工具描述长什么样”的示例代码或伪代码

建议记录文档：

- `docs/01-mcp-overview.md`
- `docs/01a-skills-and-mcp.md`

建议代码产物：

- `examples/01-jsonrpc-sample.json`
- `examples/01-tool-schema-sample.json`

### 阶段二：理解协议原理（2 到 4 天）

目标：理解 `Claude Code CLI` 连接 MCP 时的工作机制，知道它“怎么通信、怎么发现能力、怎么调用工具”。

学习内容：

- MCP 的通信模型
- `Claude Code CLI` 作为 Client 的位置与职责
- JSON-RPC 基础
- 初始化握手流程
- 能力声明（capabilities）
- Tools / Resources / Prompts 的暴露方式
- Skill 如何帮助组织文档、脚本、模板和操作步骤
- 请求与响应的数据结构
- 错误处理机制

重点问题：

- MCP 为什么常基于 stdio 或其他传输层？
- 初始化阶段交换了哪些信息？
- 工具元数据为什么重要？
- Tool call 的输入输出是如何约束的？
- 一个失败的调用应该如何返回错误？

本阶段产出：

- 一份“协议流程拆解”
- 一份“常见消息结构说明”
- 一份“错误码 / 错误场景整理”
- 一组初始化、列工具、调用工具的报文示例
- 一个本地脚本，用来模拟请求和响应数据

建议记录文档：

- `docs/02-protocol-basics.md`
- `docs/03-message-flow.md`

建议代码产物：

- `examples/02-initialize-request.json`
- `examples/02-initialize-response.json`
- `scripts/mock_mcp_messages.*`

### 阶段三：从示例到最小可用实战（3 到 5 天）

目标：亲手跑通一个最小 MCP Server，并从 `Claude Code CLI` 的使用视角理解它，完成从“能看懂”到“能做出来”的跨越。

学习内容：

- 选择一个实现语言（建议优先选你最熟悉的）
- 搭建本地开发环境
- 创建一个最小 MCP Server
- 注册一个简单工具（例如：时间查询、文件读取、字符串处理）
- 用 Skill 的方式组织示例、文档、脚本和模板
- 模拟或对照 `Claude Code CLI` 的调用方式理解连接过程
- 查看日志和调试输出

建议最小练习：

- Tool 1：返回当前时间
- Tool 2：读取指定文件内容
- Tool 3：执行一个安全的本地查询动作

重点问题：

- 工具 schema 怎么定义才清晰？
- 如何保证工具返回稳定、可解析？
- 本地调试时如何判断问题出在 Client、Server 还是传输层？

本阶段产出：

- 一个能运行的最小 MCP Server
- 一份“从零搭建过程记录”
- 一份“调试与踩坑记录”
- 一套最小可运行的工具代码

建议记录文档：

- `docs/04-first-server-setup.md`
- `docs/05-first-tools.md`
- `docs/06-debug-notes.md`

建议代码产物：

- `src/minimal_mcp_server.*`
- `src/tools/time_tool.*`
- `src/tools/file_tool.*`

### 阶段四：面向真实项目落地（5 到 7 天）

目标：把 MCP 当作 `Claude Code CLI` 的工程扩展能力来理解，而不是停留在 demo。

学习内容：

- 如何为业务系统设计 MCP 工具边界
- 如何把可复用流程沉淀成 Skill
- 工具的权限控制与安全限制
- 输入参数校验
- 错误恢复与重试策略
- 日志、监控、审计
- 如何组织多个工具
- 如何拆分多个 MCP Server
- 如何让团队可维护

重点问题：

- 哪些能力适合做成 MCP Tool，哪些不适合？
- 工具命名、描述、schema 如何设计更利于模型使用？
- 如何避免把高风险操作直接暴露给模型？
- 多工具场景下如何控制复杂度？

本阶段产出：

- 一份“业务接入设计方案”
- 一份“安全与治理清单”
- 一份“上线前检查清单”
- 一个接近真实项目结构的 MCP Server 原型

建议记录文档：

- `docs/07-production-design.md`
- `docs/08-security-checklist.md`
- `docs/09-deployment-and-ops.md`

建议代码产物：

- `src/server/`
- `src/tools/`
- `src/validators/`
- `src/logging/`

## 4. 推荐学习顺序

建议按下面顺序推进，不要一开始就陷入复杂代码细节：

1. 先理解 MCP 在 `Claude Code CLI` 中的定位和角色模型
2. 再看协议层：消息、握手、能力发现、工具调用
3. 然后做一个最小示例，把 `Claude Code CLI` 视角下的链路跑通
4. 最后再进入工程化：安全、维护、扩展、上线

这样做的原因是：

- 先建立抽象模型，后面看代码不会混乱
- 先掌握协议，再写代码时不容易“只会抄 demo”
- 先做最小闭环，再做复杂工程设计，学习效率更高

## 5. 每阶段的学习产出模板

后续每个阶段都建议按同样结构记录，方便沉淀成体系化笔记。凡是有代码生成的阶段，都要把关键代码和运行结果写进去。

建议每篇 md 使用这个模板：

```md
# 标题

## 学习目标

## 关键概念

## 我自己的理解

## 示例或实验过程

## 命令 / 配置 / 代码片段

## 代码是做什么的

## 如何运行

## 实际运行结果

## 遇到的问题

## 解决方法

## 本阶段结论

## 下一步要做什么
```

## 6. 建议的学习目录结构

为了后续把“过程文档都写进 md”，建议从一开始就按目录管理：

```text
mcp/
├── MCP_LEARNING_PLAN.md
└── docs/
    ├── 01-mcp-overview.md
    ├── 02-protocol-basics.md
    ├── 03-message-flow.md
    ├── 04-first-server-setup.md
    ├── 05-first-tools.md
    ├── 06-debug-notes.md
    ├── 07-production-design.md
    ├── 08-security-checklist.md
    └── 09-deployment-and-ops.md
└── examples/
    ├── 01-jsonrpc-sample.json
    ├── 01-tool-schema-sample.json
    ├── 02-initialize-request.json
    └── 02-initialize-response.json
└── src/
    ├── minimal_mcp_server.*
    └── tools/
└── scripts/
    └── mock_mcp_messages.*
```

## 7. 学习重点提醒

学习 MCP 时，最容易出现的误区有：

- 只看 demo，不理解协议层
- 只会调用工具，不理解工具设计原则
- 把所有能力都暴露成工具，忽略安全边界
- 只关注“能跑”，忽略可维护性和调试能力

因此你后续学习时要重点关注：

- `Claude Code CLI` 的使用语境
- 协议抽象
- 消息结构
- 工具 schema 设计
- Skill 与 Tool 的职责边界
- 代码实现与最小可运行验证
- 权限与安全
- 调试链路
- 工程化落地

## 8. 下一步安排

你现在最适合的下一步是：

1. 先完成阶段一：建立整体认知
2. 先写第一份概念文档，并生成最小消息示例
3. 然后进入阶段二，开始拆协议和交互流程
4. 接着开始写第一个最小 MCP Server

如果你愿意，我下一步可以直接继续帮你写第一篇入门文档：

- `docs/01-mcp-overview.md`

内容会包括：

- MCP 是什么
- 为什么需要 MCP
- MCP 的核心角色
- 一个完整调用链路的文字示意图
- 你应该先建立哪些正确认知
- 第一批最小代码示例（消息结构 / tool schema）
