# MCP Learn

面向 `Claude Code CLI` 的 MCP 学习仓库，内容从概念、协议到最小实战，再到工程化设计，配套 Markdown 学习文档、示例报文和可运行的 Python 学习代码。

## 你会学到什么

- MCP 在 `Claude Code CLI` 中的定位
- `Skill`、`MCP`、`Tool`、`MCP Server` 之间的关系
- 最基础的消息结构：`initialize`、`tools/list`、`tools/call`
- 一个最小可运行的学习版 MCP Server
- Tool 设计、调试、工程化和安全边界

## 仓库结构

```text
mcp/
├── MCP_LEARNING_PLAN.md
├── README.md
├── docs/
├── examples/
├── scripts/
└── src/
```

## 建议学习顺序

按下面顺序阅读最合适：

1. `MCP_LEARNING_PLAN.md`
2. `docs/01-mcp-overview.md`
3. `docs/01a-skills-and-mcp.md`
4. `docs/02-protocol-basics.md`
5. `docs/03-message-flow.md`
6. `docs/04-first-server-setup.md`
7. `docs/05-first-tools.md`
8. `docs/06-debug-notes.md`
9. `docs/07-production-design.md`
10. `docs/08-security-checklist.md`
11. `docs/09-deployment-and-ops.md`

## 示例文件说明

- `examples/`：存放最小 MCP 报文示例，适合对照协议学习
- `scripts/mock_mcp_messages.py`：打印一条完整的学习版消息流
- `src/minimal_mcp_server.py`：最小学习版服务端骨架
- `src/tools/`：示例 Tool 实现

## 运行方式

运行消息流演示：

```bash
python3 scripts/mock_mcp_messages.py
```

运行最小学习版服务端：

```bash
python3 -m src.minimal_mcp_server
```

## 适合怎么用

推荐边读文档边看代码：

1. 先看 `docs/` 里的解释
2. 再看 `examples/` 里的 JSON 结构
3. 然后运行 `scripts/` 和 `src/` 里的示例代码
4. 最后把你自己的学习过程补进对应的 Markdown 文档

## 当前定位

这套代码是学习版，不是完整生产级 MCP 实现。

它的目标是：

- 帮你快速建立正确分层认知
- 先把最小链路看懂、跑通
- 再为后续接近真实的 MCP 实现打基础
