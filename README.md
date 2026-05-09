# mimo-brief

一个轻量的 AI 日报生成器，用来把零散的学习、工作或项目进展整理成结构化中文简报。

这个项目刻意保持简单：只使用 Python 标准库，通过 OpenAI-compatible Chat Completions API 调用大模型。你可以把它接到小米 Mimo 大模型或任何兼容接口上，用来快速验证自己是真实的 AI API 使用者。

## 功能

- 从命令行输入多条事项，生成中文项目简报
- 支持自定义模型名、API 地址和温度参数
- 自动构造适合日报/周报场景的 prompt
- 提供 dry-run 模式，方便检查将发送给模型的请求内容
- 内置单元测试，覆盖 prompt 生成和客户端请求格式

## 快速开始

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

复制环境变量模板：

```bash
cp .env.example .env
```

设置你的 API 信息：

```bash
export MIMO_API_KEY="你的 API Key"
export MIMO_BASE_URL="https://api.example.com/v1"
export MIMO_MODEL="mimo-chat"
```

运行：

```bash
mimo-brief \
  --item "完成了 GitHub 项目初始化" \
  --item "正在申请小米 Mimo 免费 token" \
  --item "计划用模型生成学习日报和任务拆解"
```

如果只想查看即将发送给模型的 prompt：

```bash
mimo-brief --dry-run --item "阅读大模型 API 文档" --item "整理接入计划"
```

## 环境变量

| 变量 | 说明 | 默认值 |
| --- | --- | --- |
| `MIMO_API_KEY` | API Key | 无 |
| `MIMO_BASE_URL` | 兼容 OpenAI 的 API base URL | `https://api.openai.com/v1` |
| `MIMO_MODEL` | 模型名称 | `gpt-4o-mini` |

## 开发

运行测试：

```bash
python -m unittest
```

项目结构：

```text
src/mimo_brief/
  brief.py    # prompt 和业务输入整理
  client.py   # Chat Completions HTTP 客户端
  cli.py      # 命令行入口
tests/
  test_brief.py
```

## 适合的使用场景

- 每天把工作记录整理成 AI 日报
- 把学习笔记转成待办事项
- 将项目进展压缩成给团队或导师看的简报
- 验证小米 Mimo token 或其他大模型 token 是否能正常调用

