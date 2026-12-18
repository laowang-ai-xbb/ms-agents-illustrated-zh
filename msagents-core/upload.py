# -*- coding: utf-8 -*-
"""创建并部署 laowang-ai-xbb/ms-agents-illustrated-zh。

使用本机 git credential 获取 GitHub token；Contents API 自动处理已存在文件的 sha。
完成上传后设置仓库简介、topics 与 GitHub Pages。不会输出 token。
"""
import base64
import http.client
import json
import os
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request


def gh_token():
    out = subprocess.run(
        ["git", "credential", "fill"],
        input="protocol=https\nhost=github.com\n\n", capture_output=True, text=True,
        check=True, timeout=15
    ).stdout
    for line in out.splitlines():
        if line.startswith("password="):
            return line.split("=", 1)[1]
    raise RuntimeError("no github token via credential fill")


TOKEN = gh_token()
REPO = "laowang-ai-xbb/ms-agents-illustrated-zh"
REPO_API = "https://api.github.com/repos/" + REPO
API = REPO_API + "/contents"
WS = os.path.dirname(os.path.abspath(__file__))
DESCRIPTION = ("微软教你造 AI 智能体｜AI Agents for Beginners 中文零基础图解教程：14 课、28 张双端图解、86 张术语卡、82 道自测，单文件 HTML 离线可读。")
HOMEPAGE = "https://laowang-ai-xbb.github.io/ms-agents-illustrated-zh/"
TOPICS = ["microsoft", "ai-agents", "agentic-ai", "mcp", "foundry", "multi-agent", "context-engineering", "visual-guide", "chinese", "education", "tutorial"]


def _decode(raw):
    text = raw.decode("utf-8", errors="replace")
    if not text:
        return {}
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {"message": text[:500]}


def api(url, method="GET", data=None):
    body = json.dumps(data, ensure_ascii=False).encode("utf-8") if data is not None else None
    for attempt in range(3):
        req = urllib.request.Request(url, data=body, method=method)
        req.add_header("Authorization", "token " + TOKEN)
        req.add_header("Accept", "application/vnd.github+json")
        req.add_header("User-Agent", "WorkBuddy-Evals-Deploy")
        req.add_header("X-GitHub-Api-Version", "2022-11-28")
        if data is not None:
            req.add_header("Content-Type", "application/json")
        try:
            with urllib.request.urlopen(req, timeout=60) as response:
                return response.status, _decode(response.read())
        except urllib.error.HTTPError as exc:
            return exc.code, _decode(exc.read())
        except (http.client.IncompleteRead, ConnectionError, TimeoutError,
                urllib.error.URLError) as exc:
            if attempt == 2:
                return 502, {"message": "network retries exhausted: %s" % exc}
            time.sleep(1 + attempt)
    return 502, {"message": "network retries exhausted"}


def ensure_repo():
    status, response = api(REPO_API)
    if status == 200:
        print("REPO exists:", REPO)
        return
    if status != 404:
        raise RuntimeError("repo lookup failed: %s %s" % (status, response))
    status, response = api("https://api.github.com/user/repos", "POST", {
        "name": "ms-agents-illustrated-zh",
        "description": DESCRIPTION,
        "homepage": HOMEPAGE,
        "private": False,
        "has_issues": True,
        "has_wiki": False,
        "auto_init": True,
        "default_branch": "main",
    })
    if status != 201:
        raise RuntimeError("repo create failed: %s %s" % (status, response))
    print("REPO created:", response.get("html_url", REPO))


def upload(local, remote, message):
    remote_q = urllib.parse.quote(remote)
    with open(os.path.join(WS, local), "rb") as file:
        content = base64.b64encode(file.read()).decode("ascii")
    status, response = 502, {"message": "no attempt"}
    for attempt in range(6):
        sha = None
        cur_status, current = api(API + "/" + remote_q)
        if cur_status == 200:
            sha = current.get("sha")
        data = {"message": message, "content": content, "branch": "main"}
        if sha:
            data["sha"] = sha
        status, response = api(API + "/" + remote_q, "PUT", data)
        if status in (200, 201):
            print("OK  [%s] %s" % (status, remote), flush=True)
            return status, remote
        msg = response.get("message", "") if isinstance(response, dict) else str(response)
        if status == 422 and "sha" in msg:
            time.sleep(1 + attempt)
            continue
        if status >= 500:
            time.sleep(1 + attempt)
            continue
        break
    print("ERR [%s] %s" % (status, remote), flush=True)
    print("   ", json.dumps(response, ensure_ascii=False)[:400], flush=True)
    return status, remote


def configure_repo():
    status, response = api(REPO_API, "PATCH", {
        "description": DESCRIPTION, "homepage": HOMEPAGE, "has_wiki": False,
    })
    print("REPO metadata:", status, flush=True)
    status, response = api(REPO_API + "/topics", "PUT", {"names": TOPICS})
    print("TOPICS:", status, len(TOPICS), flush=True)
    status, response = api(REPO_API + "/pages", "POST", {
        "source": {"branch": "main", "path": "/"},
    })
    if status == 409:
        status, response = api(REPO_API + "/pages", "PUT", {
            "source": {"branch": "main", "path": "/"},
        })
    if status not in (200, 201, 204, 409):
        raise RuntimeError("pages setup failed: %s %s" % (status, response))
    print("PAGES:", status, HOMEPAGE, flush=True)


if __name__ == "__main__":
    ensure_repo()
    jobs = [
        ("../微软AI智能体-零基础图解教程.html", "微软AI智能体-零基础图解教程.html", "docs: 完整版 HTML"),
        ("../微软AI智能体-零基础图解教程.html", "index.html", "docs: GitHub Pages 入口"),
        ("../微软AI智能体-小红书小工具.zip", "微软AI智能体-小红书小工具.zip", "docs: 小红书小工具 zip"),
        ("../微软Agent-icon与封面.zip", "微软Agent-icon与封面.zip", "docs: 图标封面 zip"),
        ("repo_readme.md", "README.md", "docs: README"),
        ("llms.txt", "llms.txt", "docs: llms.txt AI 爬虫索引"),
        ("../deploy-stage/LICENSE", "LICENSE", "chore: MIT license"),
        ("../msagents-minitool/index.html", "msagents-minitool/index.html", "chore: 小工具入口"),
        ("../msagents-minitool/app.js", "msagents-minitool/app.js", "chore: 小工具脚本"),
        ("../msagents-minitool/avatar.png", "msagents-minitool/avatar.png", "chore: 小工具头像"),
        ("build.py", "msagents-core/build.py", "chore: 生成工程 build"),
        ("content.py", "msagents-core/content.py", "chore: 生成工程 content"),
        ("lessons.py", "msagents-core/lessons.py", "chore: 生成工程 lessons"),
        ("extra_bank.py", "msagents-core/extra_bank.py", "chore: 题库 40 题"),
        ("mobile_figs.py", "msagents-core/mobile_figs.py", "chore: 移动图解"),
        ("ghpath.py", "msagents-core/ghpath.py", "chore: GitHub mark 渲染器"),
        ("gh-mark-official.png", "msagents-core/gh-mark-official.png", "chore: 官方 GitHub mark 缓存"),
        ("make_assets.py", "msagents-core/make_assets.py", "chore: 图标封面生成"),
        ("make_microsoft_assets.py", "msagents-core/make_microsoft_assets.py", "chore: Fluent 图标封面生成器"),

        ("pack.py", "msagents-core/pack.py", "chore: 打包脚本"),
        ("verify.cjs", "msagents-core/verify.cjs", "chore: 回归测试"),
        ("upload.py", "msagents-core/upload.py", "chore: 上传器超时重试与失败退出"),
        ("图标-微软Agent-星芒-深色.png", "assets/icon-msagent-dark.png", "docs: 星芒图标深色版"),
        ("图标-微软Agent-星芒-蓝色.png", "assets/icon-msagent-blue.png", "docs: 星芒图标蓝色版"),
        ("封面-微软Agent-A-大厂亲授.png", "assets/cover-msagent-a.png", "docs: 封面大厂实战版"),
        ("封面-微软Agent-B-零基础也能学.png", "assets/cover-msagent-b.png", "docs: 封面零基础也能学版"),
    ]
    failures = []
    for local, remote, message in jobs:
        status, name = upload(local, remote, message)
        if status not in (200, 201):
            failures.append((name, status))
    if failures:
        raise RuntimeError("upload failures: %s" % failures)
    configure_repo()
    print("done:", len(jobs), "files", flush=True)
