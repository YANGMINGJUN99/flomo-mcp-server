---
name: flomo-mcp
description: Flomo Pro MCP 服务器 — 读写笔记、搜索、标签管理、统计。通过 MCP 协议让任何 AI Agent 都能调 Flomo
version: 1.0.0
author: 杨铭钧
license: MIT
platforms: [linux, macos, windows]
prerequisites:
  env:
    - FLOMO_API_URL
    - FLOMO_PRO_TOKEN
---

# Flomo MCP Server

Flomo Pro MCP 服务器，让 AI Agent 读写 Flomo 笔记。

## 功能

| 操作 | 说明 |
|------|------|
| `write` | 写笔记（无需 Pro） |
| `list` | 列出笔记（需 Pro Token） |
| `search` | 搜索笔记（需 Pro Token） |
| `tags` | 列出所有标签 |
| `stats` | 获取统计 |
| `get` | 获取单条笔记 |

## 安装

### 1. 配置环境变量

```bash
# Flomo webhook URL（写笔记用）
export FLOMO_API_URL=https://flomoapp.com/iwh/xxxxxx/xxxxxx/

# Flomo Pro Token（读笔记用，Pro 用户）
export FLOMO_PRO_TOKEN=fk_xxxxxxxxxxxx
```

### 2. 注册 MCP 服务器

```bash
hermes mcp add flomo --command "python /path/to/flomo_mcp.py"
```

### 3. 测试

```bash
echo '{"action":"write","content":"测试笔记 #mcp"}' | python flomo_mcp.py
```

## 脚本

脚本位于 `scripts/flomo_mcp.py`，支持 stdin/stdout 的 MCP 协议。任何支持 MCP 的 Agent 都可以通过管道调用。
