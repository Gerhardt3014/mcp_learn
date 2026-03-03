# 02. 协议基础：Claude Code CLI 如何通过 MCP 发现和调用工具

## 学习目标

这一节开始进入协议层。

目标不是让你背协议细节，而是让你先看懂在 `Claude Code CLI` 作为 Client 时，一次最基础的 MCP 交互大概长什么样。

完成这一节后，你应该能做到：

- 理解为什么 MCP 常用结构化消息通信
- 看懂最基础的请求和响应格式
- 理解初始化、列工具、调用工具这三类核心动作
- 理解为什么 Tool 的描述会直接影响调用效果

## 先抓住一个核心事实

在 `Claude Code CLI` 中使用 MCP 时，你可以先把整个过程理解成：

- `Claude Code CLI` 作为 Client
- 外部能力提供方作为 MCP Server
- 双方通过结构化消息交换信息

你现在不需要先关心底层所有实现细节，只要先知道：

- Client 要先知道 Server 支持什么
- Server 要清楚描述自己提供什么
- 调用必须带结构化参数
- 返回也必须是结构化结果

这就是协议存在的意义。

## 为什么需要结构化消息

如果没有结构化消息，问题会非常多：

- Client 不知道当前是在请求什么动作
- 无法稳定区分“成功结果”和“错误结果”
- 很难把一次请求和对应响应匹配起来
- Tool 参数无法做可靠校验

所以，MCP 会采用类似 JSON-RPC 这样的结构化消息风格来组织请求和响应。

你可以把它理解成：

- 不是发“自然语言指令”
- 而是发“机器可解析的调用消息”

## 最小消息结构

先看一个最小请求：

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/list",
  "params": {}
}
```

这里的核心字段：

- `jsonrpc`：协议格式版本标识
- `id`：请求编号，用来匹配后续响应
- `method`：这次要执行的协议动作
- `params`：动作参数

你可以把它理解成一个“标准函数调用信封”。

## 最小成功响应

对应的成功响应通常会有 `result`：

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "tools": [
      {
        "name": "get_time",
        "description": "Return current local time"
      }
    ]
  }
}
```

这里要抓住两个点：

- `id` 必须和请求一致，方便 Client 对应起来
- 成功结果放在 `result`

## 最小失败响应

如果调用失败，通常不会返回 `result`，而是返回 `error`：

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "error": {
    "code": -32601,
    "message": "Method not found"
  }
}
```

这表示：

- 这次请求失败了
- 失败原因是方法不存在

你现在不用先死记错误码，但要先建立一个认知：

- 成功和失败在协议层必须明确区分

## 在 Claude Code CLI 中，最核心的 3 类动作

前期学习里，最重要的是先看懂下面 3 类交互。

### 1. 初始化

初始化是 Client 和 Server 建立“我是谁、我支持什么”的第一步。

它的目标通常是：

- 确认协议版本
- 确认双方能力
- 建立后续通信的上下文

你可以把它理解成“握手”。

### 2. 列出可用工具

在握手之后，`Claude Code CLI` 需要知道：

- 有哪些 Tool
- 每个 Tool 是做什么的
- 每个 Tool 需要什么参数

这一步本质是在做“能力发现”。

### 3. 调用具体工具

当 Client 选定一个 Tool 之后，就会发起结构化调用：

- 指定要调用哪个 Tool
- 带上符合 schema 的参数
- 等待结构化结果

这一步本质是在做“能力执行”。

## 为什么 Tool 描述这么重要

很多初学者只看“能不能调用”，但在 `Claude Code CLI` 里，真正影响可用性的往往是 Tool 描述本身。

一个 Tool 描述至少包含：

- 名称
- 描述
- 输入参数结构（schema）

这三项会直接影响：

- Client 能不能知道这个工具适合做什么
- 参数能不能构造正确
- 调用结果能不能稳定

一个差的 Tool 定义会导致：

- 名字含糊，看不出用途
- 描述太短，无法判断适用场景
- schema 不清楚，参数经常传错

所以你后面学 MCP，一定要把“工具设计”当作核心内容，而不是附属内容。

## 一个简化的调用链路

你可以先用下面这个最小链路理解协议流程：

1. `Claude Code CLI` 连接某个 MCP Server
2. Client 发起初始化请求
3. Server 返回初始化结果
4. Client 发起 `tools/list`
5. Server 返回 Tool 列表和描述
6. Client 选择某个 Tool
7. Client 发起 `tools/call`
8. Server 执行 Tool 并返回结果

你后面看到的复杂实现，基本都围绕这条主链展开。

## 第一段练习代码：初始化请求（示意）

下面是一个简化版初始化请求示意：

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

这里你先只需要理解：

- `method` 是 `initialize`
- `clientInfo` 用来说明客户端身份

这表示：`Claude Code CLI` 作为 Client，先告诉对方“我是谁”，然后开始握手。

## 第二段练习代码：调用 Tool（示意）

下面是一个简化版工具调用示意：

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

这里表达的意思是：

- 调用名为 `get_time` 的 Tool
- 参数对象里传入 `timezone`

你现在先不用关注完整字段是否和某个具体实现完全一致，重点是理解这种模式：

- 先指定 Tool
- 再按 schema 传参数

## 本节代码文件怎么配合学习

这一节你可以配合两个示例文件一起看：

- `examples/01-jsonrpc-sample.json`
- `examples/01-tool-schema-sample.json`

你学习时可以这样做：

1. 先看字段结构
2. 再对照文档理解每个字段的作用
3. 试着自己修改工具名和参数
4. 再自己写一份新的 Tool 描述

这一步的目标仍然不是完整运行，而是“看懂协议对象”。

## 本节建议练习

建议做 3 个最小练习：

1. 自己写一个 `initialize` 请求
2. 自己写一个 `tools/call` 请求
3. 自己给 `read_file` 设计一个最小 Tool schema

写完后，问自己两个问题：

1. 这个消息是不是结构化的、可解析的？
2. 如果我是 `Claude Code CLI`，我能不能靠这份描述稳定调用它？

## 本节结论

这一节你先建立 4 个协议层认知：

- `Claude Code CLI` 在这里可以先理解成 MCP Client
- MCP 的核心交互依赖结构化消息
- 初始化、列工具、调用工具是最重要的三类动作
- Tool 的名称、描述和 schema 会直接影响调用质量

## 下一步要做什么

下一节会继续深入，专门拆：

- 初始化握手到底交换了什么
- `tools/list` 和 `tools/call` 的消息流怎么串起来
- 成功、失败和调试时应该看哪里

到那一步，你就会从“看懂消息结构”进入“看懂完整交互链路”。
