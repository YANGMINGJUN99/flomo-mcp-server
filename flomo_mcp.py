#!/usr/bin/env python3
"""Flomo MCP Server — 读写 Flomo 笔记"""
import json, os, sys, urllib.request, urllib.parse

FLOMO_WEBHOOK = os.environ.get("FLOMO_API_URL", "")
FLOMO_TOKEN = os.environ.get("FLOMO_PRO_TOKEN", "")

def handle_request(req):
    """处理 MCP 请求"""
    action = req.get("action", "")
    
    if action == "write":
        return write_memo(req.get("content", ""), req.get("tags", []))
    elif action == "list":
        return list_memos(req.get("limit", 20), req.get("offset", 0))
    elif action == "search":
        return search_memos(req.get("keyword", ""))
    elif action == "tags":
        return list_tags()
    elif action == "stats":
        return get_stats()
    elif action == "get":
        return get_memo(req.get("slug", ""))
    else:
        return {"error": f"未知操作: {action}"}

def write_memo(content, tags=None):
    """写笔记"""
    if not content:
        return {"error": "内容不能为空"}
    text = content
    if tags:
        text += " " + " ".join(f"#{t}" for t in tags)
    data = json.dumps({"content": text, "content_type": "markdown"}).encode()
    try:
        req = urllib.request.Request(FLOMO_WEBHOOK, data=data, 
            headers={"Content-Type": "application/json"})
        resp = urllib.request.urlopen(req, timeout=10)
        return json.loads(resp.read())
    except Exception as e:
        return {"error": str(e)}

def list_memos(limit=20, offset=0):
    """列出笔记（需 Pro Token）"""
    if not FLOMO_TOKEN:
        return {"error": "需要 FLOMO_PRO_TOKEN"}
    try:
        params = urllib.parse.urlencode({"limit": limit, "offset": offset})
        url = f"https://flomoapp.com/api/v1/memo/list?{params}"
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {FLOMO_TOKEN}"})
        resp = urllib.request.urlopen(req, timeout=10)
        return json.loads(resp.read())
    except Exception as e:
        return {"error": str(e)}

def search_memos(keyword):
    """搜索笔记（需 Pro Token）"""
    if not FLOMO_TOKEN:
        return {"error": "需要 FLOMO_PRO_TOKEN"}
    try:
        params = urllib.parse.urlencode({"q": keyword})
        url = f"https://flomoapp.com/api/v1/memo/search?{params}"
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {FLOMO_TOKEN}"})
        resp = urllib.request.urlopen(req, timeout=10)
        return json.loads(resp.read())
    except Exception as e:
        return {"error": str(e)}

def list_tags():
    """列出所有标签"""
    if not FLOMO_TOKEN:
        return {"error": "需要 FLOMO_PRO_TOKEN"}
    try:
        url = "https://flomoapp.com/api/v1/tag/list"
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {FLOMO_TOKEN}"})
        resp = urllib.request.urlopen(req, timeout=10)
        return json.loads(resp.read())
    except Exception as e:
        return {"error": str(e)}

def get_stats():
    """获取统计"""
    if not FLOMO_TOKEN:
        return {"error": "需要 FLOMO_PRO_TOKEN"}
    try:
        url = "https://flomoapp.com/api/v1/memo/stats"
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {FLOMO_TOKEN}"})
        resp = urllib.request.urlopen(req, timeout=10)
        return json.loads(resp.read())
    except Exception as e:
        return {"error": str(e)}

def get_memo(slug):
    """获取单条笔记"""
    if not FLOMO_TOKEN:
        return {"error": "需要 FLOMO_PRO_TOKEN"}
    try:
        url = f"https://flomoapp.com/api/v1/memo/{slug}"
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {FLOMO_TOKEN}"})
        resp = urllib.request.urlopen(req, timeout=10)
        return json.loads(resp.read())
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    # MCP 协议：从 stdin 读 JSON，处理，输出 JSON 到 stdout
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
            result = handle_request(req)
            print(json.dumps(result, ensure_ascii=False))
            sys.stdout.flush()
        except json.JSONDecodeError:
            print(json.dumps({"error": "无效的 JSON"}))
            sys.stdout.flush()
