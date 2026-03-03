# 03. 消息流：Claude Code CLI 中一次完整的 MCP 交互是怎么串起来的

## 学习目标

这一节的重点是把前面零散的消息对象，串成一条完整链路。

看完后你应该能做到：

- 看懂一次最小 MCP 交互的先后顺序
- 知道初始化、列工具、调用工具之间的依赖关系
- 知道调试时应该优先看哪一段消息

## 先看完整主链路

在 `Claude Code CLI` 里，一次最小可理解的 MCP 交互，可以先抽象成这 4 步：

1. Client 连接到 MCP Server
2. Client 发起 `initialize`
3. Client 发起 `tools/list`
4. Client 发起 `tools/call`

也就是说：

- 没初始化，后面通常没有稳定上下文
- 不知道有哪些 Tool，就没法稳定调用
- 知道 Tool 之后，才进入真正执行阶段

## 第一步：建立连接

这一层你先不用过度钻底层实现，前期只需要知道：

- `Claude Code CLI` 需要先连上某个 MCP Server
- 后续所有协议消息，都是建立在这个连接之上

你可以把这一步理解成“先把通道打通”。

如果这一步有问题，后面现象通常会是：

- 没有任何工具被发现
- 初始化请求发不出去
- 请求超时或无响应

所以调试时，第一件事永远是先确认：连接是不是存在。

## 第二步：初始化（initialize）

初始化是整个交互的起点。

它的作用可以先理解成三件事：

- 说明 Client 身份
- 建立协议上下文
- 确认双方可以继续往下通信

一个简化版初始化请求：

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "initialize",
  "params": {
    "clientInfo": {
      "name": "claude-code-cli",
      "version": "learning-demo"
    }
  }
}
```

对应的简化版响应：

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "serverInfo": {
      "name": "demo-mcp-server",
      "version": "0.1.0"
    },
    "capabilities": {
      "tools": {}
    }
  }
}
```

你现在要抓住的重点不是每个字段细节，而是：

- 初始化成功后，Client 才知道“对面是谁”
- Client 也会知道“对面大概支持哪些能力”

## 第三步：获取工具列表（tools/list）

初始化完成后，下一步通常是能力发现。

也就是 `Claude Code CLI` 会问：

- 你到底提供了哪些 Tool？
- 它们分别做什么？
- 参数要求是什么？

一个最小 `tools/list` 请求：

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/list",
  "params": {}
}
```

一个最小 `tools/list` 响应：

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "result": {
    "tools": [
      {
        "name": "get_time",
        "description": "Return current local time for a given timezone",
        "inputSchema": {
          "type": "object",
          "properties": {
            "timezone": {
              "type": "string"
            }
          },
          "required": ["timezone"]
        }
      }
    ]
  }
}
```

这一段最关键的意义是：

- 让 Client 发现可用能力
- 让 Client 知道参数结构

如果这一步返回的信息模糊，后面的调用就会不稳定。

## 第四步：调用工具（tools/call）

知道 Tool 之后，才进入真正执行。

例如调用 `get_time`：

```json
{
  "jsonrpc": "2.0",
  "id": 3,
  "method": "tools/call",
  "params": {
    "name": "get_time",
    "arguments": {
      "timezone": "Asia/Shanghai"
    }
  }
}
```

对应的简化版成功响应：

```json
{
  "jsonrpc": "2.0",
  "id": 3,
  "result": {
    "content": [
      {
        "type": "text",
        "text": "2026-03-03T20:00:00+08:00"
      }
    ]
  }
}
```

你要注意这一步的核心逻辑：

- `name` 决定调用哪个 Tool
- `arguments` 必须符合该 Tool 的 schema
- 返回结果应该稳定、可解析

## 一张顺序图（文字版）

可以先把整条链理解成下面这样：

1. `Claude Code CLI` 连接到 MCP Server
2. `Claude Code CLI` 发送 `initialize`
3. MCP Server 返回初始化结果和基本能力
4. `Claude Code CLI` 发送 `tools/list`
5. MCP Server 返回可用 Tool 列表
6. `Claude Code CLI` 选择合适 Tool
7. `Claude Code CLI` 发送 `tools/call`
8. MCP Server 执行 Tool
9. MCP Server 返回调用结果

这就是最常见的主消息流。

## 为什么这个顺序不能乱

前期你必须建立这个顺序感，因为很多问题本质上都是“前一步没完成，后一步自然失败”。

比如：

- 没初始化就调用 Tool：上下文可能不完整
- 没拿到 Tool 列表就直接调用：可能名字、参数都不对
- Tool schema 不清楚就调用：高概率参数错误

所以排错时，不要一上来就盯着业务逻辑，要先回到顺序本身。

## 调试时优先看哪里

在 `Claude Code CLI` 场景里，如果你发现“工具用不了”，先按这个顺序排：

### 1. 看初始化有没有成功

如果初始化失败，后面问题都没有继续分析的价值。

重点看：

- 有没有响应
- `id` 是否匹配
- 是 `result` 还是 `error`

### 2. 看 `tools/list` 有没有返回正确工具

如果工具列表里没有目标 Tool，后面自然无法稳定调用。

重点看：

- Tool 名字是否正确
- 描述是否清晰
- `inputSchema` 是否完整

### 3. 看 `tools/call` 参数是否符合 schema

很多调用失败，不是 Server 挂了，而是参数传错了。

重点看：

- 参数名是否一致
- 参数类型是否正确
- 必填字段是否都提供了

### 4. 看返回的是结果还是错误

不要只看“有没有回东西”，要区分：

- 成功：`result`
- 失败：`error`

这会直接决定你是该去看工具实现，还是先修协议调用格式。

## 一个典型错误场景

假设 `get_time` 的 schema 要求：

```json
{
  "timezone": "string"
}
```

但你错误地传成：

```json
{
  "zone": "Asia/Shanghai"
}
```

那即使连接正常、初始化正常、工具也存在，调用还是会失败。

这个例子是为了说明：

- 协议链路没问题
- 也不代表业务调用就一定成功

Tool schema 和参数匹配，是实际使用里最常见的问题之一。

## 本节代码文件怎么配合学习

这一节建议你配合看这些文件：

- `examples/01-jsonrpc-sample.json`
- `examples/01-tool-schema-sample.json`
- `examples/02-initialize-request.json`
- `examples/02-initialize-response.json`

建议学习方式：

1. 先看 `initialize` 请求和响应
2. 再看 `tools/list` 示例
3. 最后自己手写一个 `tools/call`

这样你会形成完整顺序感。

## 本节建议练习

做 3 个小练习：

1. 自己把 4 步主链路按顺序写成一段文字
2. 自己写一个 `read_file` 的 `tools/call` 请求
3. 故意写错一个参数名，模拟一次失败调用

这一步练的不是“会不会写代码”，而是“有没有协议顺序感”。

## 本节结论

在 `Claude Code CLI` 中，一次最小的 MCP 交互主线是：

- 先连接
- 再初始化
- 再发现 Tool
- 再调用 Tool

你后面看任何更复杂的实现，本质上都可以拆回这条主链。

## 下一步要做什么

下一步就可以开始进入“代码感更强”的阶段了：

- 一方面继续补一个消息模拟脚本
- 另一方面开始准备最小 MCP Server 的代码骨架

到那一步，你会从“看懂消息”过渡到“开始自己写最小实现”。
