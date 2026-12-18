# -*- coding: utf-8 -*-
"""把微软《AI Agents for Beginners》组装成单文件中文图解 HTML。
   复用既有教程的交互骨架，内容严格基于官方中文课程内容，配色与品牌符号切换为微软 AI 智能体 版本。"""
import io, os, re, json, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(os.path.dirname(ROOT), 'AI智能体零基础学习教程.html')
OUT = os.path.join(os.path.dirname(ROOT), '微软AI智能体-零基础图解教程.html')
sys.path.insert(0, ROOT)
from lessons import LESSONS
from content import ANSWERS
from extra_bank import CH1, CH2, CH3
from mobile_figs import make_mobile_figure

TITLE = '微软教你造 AI 智能体｜零基础图解教程'
SHORT = '微软教你造 AI 智能体'
DESC = ('微软《AI Agents for Beginners》中文零基础图解版：'
        '从智能体是什么、框架怎么选，到工具调用、规划、多智能体、记忆、可观测性、部署与安全治理，'
        '把官方 19 课重组为 14 课，不需要编程基础。')
SRC_URL = 'https://github.com/microsoft/ai-agents-for-beginners'

s = io.open(BASE, encoding='utf-8').read()
orig = len(s)

# ---------- 1. head 元信息 ----------
s = re.sub(r'<title>.*?</title>', '<title>' + TITLE + '</title>', s, count=1)
s = re.sub(r'<meta name="description" content="[^"]*"',
           '<meta name="description" content="' + DESC + '"', s, count=1)
s = re.sub(r'<meta name="keywords" content="[^"]*"',
           '<meta name="keywords" content="微软,AI智能体,Agent,MAF,Foundry,工具调用,多智能体,MCP,上下文工程,零基础图解教程"',
           s, count=1)
s = re.sub(r'<meta property="og:title" content="[^"]*"',
           '<meta property="og:title" content="' + SHORT + '"', s, count=1)
s = re.sub(r'<meta property="og:description" content="[^"]*"',
           '<meta property="og:description" content="14 节中文图解课，把微软 AI 智能体入门课讲成零基础也能懂的指南。"', s, count=1)

# ---------- 2. JSON-LD ----------
ld_start = s.index('<script type="application/ld+json">')
ld_end = s.index('</script>', ld_start) + len('</script>')
chapters = []
for i, lv in enumerate(LESSONS):
    m = re.search(r'<h2>(.*?)<span class="lesson-tag"', lv)
    name = re.sub('<[^>]+>', '', m.group(1)).strip() if m else '第 %d 课' % i
    chapters.append({'@type': 'Chapter', 'name': '第 %d 课 %s' % (i, name), 'position': i + 1})
chapters.append({'@type': 'Chapter', 'name': '术语速查表', 'position': 15})
ld = {
    '@context': 'https://schema.org', '@type': 'LearningResource',
    'name': TITLE, 'description': DESC, 'inLanguage': 'zh-CN',
    'learningResourceType': 'tutorial', 'educationalLevel': 'beginner',
    'teaches': ['AI智能体', '智能体框架', '工具调用', '规划设计', '多智能体',
                'Agentic RAG', '上下文工程', 'Agent记忆', '可观测性与安全'],
    'license': 'https://creativecommons.org/licenses/by/4.0/', 'isAccessibleForFree': True,
    'author': [
        {'@type': 'Organization', 'name': 'Microsoft（课程原名《AI Agents for Beginners》）'},
        {'@type': 'Person', 'name': '老王AI瞎bb（中文图解版）', 'url': 'https://github.com/laowang-ai-xbb'}
    ],
    'citation': SRC_URL, 'hasPart': chapters
}
s = s[:ld_start] + '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=2) + '\n</script>' + s[ld_end:]

# ---------- 3. 侧边栏目录 ----------
nav_groups = [
    ('起步 · 认识智能体', [(0, '课程导览'), (1, '什么是智能体'), (2, '框架怎么选'), (3, '设计原则')]),
    ('核心 · 让智能体会干活', [(4, '工具与函数调用'), (5, 'Agentic RAG'), (6, '可信与安全'), (7, '规划设计')]),
    ('进阶 · 团队与自我改进', [(8, '多智能体'), (9, '元认知'), (10, '可观测评估'), (11, '三种协议'), (12, '上下文与记忆')]),
    ('收尾 · 上线与治理', [(13, '部署与回执')]),
]
nav = '<aside class="sidebar" aria-label="课程目录">\n'
nav += ('  <div class="brand">\n    <div class="brand-top">\n      <div class="logo"><span class="dot">✦</span><span class="logo-text">' + SHORT + '</span></div>\n'
        '      <button class="drawer-close" data-act="close" aria-label="关闭目录">×</button>\n    </div>\n'
        '    <p>微软AI 智能体 中文图解版<br>官方 19 课重组为 14 课 + 1 张术语表</p>\n  </div>\n  <nav>\n')
for gt, items in nav_groups:
    nav += '    <div class="nav-group">\n      <div class="gt">' + gt + '</div>\n'
    for n, label in items:
        nav += '      <a href="#c%d"><span class="n">%d</span><span class="lbl">%s</span></a>\n' % (n, n, label)
    nav += '    </div>\n'
nav += ('    <div class="nav-group">\n      <div class="gt">附录 · 查与练</div>\n'
        '      <a href="#gloss"><span class="n">★</span><span class="lbl">术语速查表</span></a>\n'
        '      <a href="#exams"><span class="n">✎</span><span class="lbl">章节测试</span></a>\n'
        '      <a href="#finalexam"><span class="n">🏁</span><span class="lbl">全书测试</span></a>\n'
        '    </div>\n  </nav>\n</aside>')
a = s.index('<aside class="sidebar"')
b = s.index('</aside>', a) + len('</aside>')
s = s[:a] + nav + s[b:]

# ---------- 4. hero 区 ----------
LEAD = ('<p class="lead">把微软《AI Agents for Beginners》官方 19 课按零基础学习逻辑重组为 14 课：'
        '从智能体是什么、框架怎么选，到工具调用、规划、多智能体、记忆、上线部署与安全治理，'
        '全程基于官方中文课程内容改编，不需要编程基础。</p>')
s = re.sub(r'<b>\d+</b><span>节课程</span>', '<b>14</b><span>节课程</span>', s, count=1)
s = re.sub(r'<b>\d+</b><span>张原创图解</span>', '<b>14</b><span>张原创图解</span>', s, count=1)
s = re.sub(r'<b>\d+</b><span>张术语卡</span>', '<b>86</b><span>张术语卡</span>', s, count=1)
s = re.sub(r'<p class="lead">.*?</p>', LEAD, s, count=1, flags=re.S)
s = re.sub(r'目标 · 从 0 到看懂.*?<]*', '目标 · 从 0 到看懂 AI 智能体怎么落地', s, count=1)
s = re.sub(r'(<h1[^>]*>).*?(</h1>)', r'\1' + SHORT + r'\2', s, count=1, flags=re.S)
# hero 签名/reads
s = s.replace('微软教你造 AI 智能体', SHORT)
s = s.replace('微软教你造 AI 智能体', SHORT)

# ---------- 5. 课程正文 ----------
a = s.index('<section class="lesson" id="c0">')
b = s.index('<section class="lesson" id="exams">')
body = '\n<!-- ==================== 正文：fast.ai 深度学习 ==================== -->\n'
body += '\n\n'.join(LESSONS) + '\n\n'
s = s[:a] + body + s[b:]
# 课内自测的权威答案随 DOM 输出
if len(LESSONS) != len(ANSWERS):
    raise RuntimeError('LESSONS 与 ANSWERS 数量不一致')
for _qi, _answer in enumerate(ANSWERS):
    _old = '<div class="quiz" data-quiz="%d">' % _qi
    _new = '<div class="quiz" data-quiz="%d" data-correct="%d">' % (_qi, _answer)
    if s.count(_old) != 1:
        raise RuntimeError('课内自测序号异常: %d' % _qi)
    s = s.replace(_old, _new, 1)

# ---------- 6. 术语表 ----------
GLOSS = [
 ('AI 智能体', 'AI Agent', '课程定义：LLM + 状态 + 工具，能采取行动的系统。'),
 ('智能体框架', 'Agentic Framework', '搭智能体用的现成积木与运行环境。'),
 ('Microsoft Agent Framework', 'MAF', '微软统一的生产级智能体 SDK。'),
 ('Foundry Agent Service', 'Foundry Agent Service', '微软托管的智能体运行平台。'),
 ('环境', 'Environment', '智能体所处的外部世界，如预订平台。'),
 ('传感器', 'Sensor', '感知环境的输入，如查空房和价格。'),
 ('执行器', 'Actuator', '真正动手改变环境的输出，如订房取消。'),
 ('短期记忆', 'Short-term Memory', '只看当前对话的记忆。'),
 ('长期记忆', 'Long-term Memory', '跨会话保存的偏好与事实。'),
 ('简单反射型', 'Simple Reflex', '看到条件就直接反应的智能体。'),
 ('基于目标', 'Goal-based', '盯着目标选择行动的智能体。'),
 ('多智能体系统', 'MAS', '多个智能体分工合作的系统。'),
 ('编排', 'Orchestration', '决定下一步由谁做什么的调度大脑。'),
 ('声明式代理', 'Declarative Agent', '由平台管编排和运行时。'),
 ('提示代理', 'Prompt Agent', 'Foundry 里由平台托管的提示式代理。'),
 ('托管代理', 'Hosted Agent', '由用户代码编排、平台托管运行的代理。'),
 ('Copilot harness', 'Copilot harness', '课程里讲：是运行时，不是新的智能体类型。'),
 ('设计原则', 'Design Principles', '以人为本的 UX 原则，不是规定架构。'),
 ('透明度', 'Transparency', '让用户知道 AI 参与及反馈方式。'),
 ('控制权', 'Control', '用户能自定义偏好、随时接管。'),
 ('一致性', 'Consistency', '跨设备、多模态体验一致。'),
 ('人在回路', 'Human-in-the-loop', '关键动作由人批准或终止。'),
 ('工具使用', 'Tool Use', '让模型调用外部代码或 API 的模式。'),
 ('函数调用', 'Function Calling', '模型按结构输出要调用的函数与参数。'),
 ('@tool', '@tool', 'MAF 里把函数变成工具的装饰器。'),
 ('MCPStreamableHTTPTool', 'MCPStreamableHTTPTool', '从 MCP 服务器加载工具的组件。'),
 ('Code Interpreter', 'Code Interpreter', 'Foundry 提供的托管代码执行工具。'),
 ('注入风险', 'Injection Risk', '诱导模型执行恶意指令的安全风险。'),
 ('Agentic RAG', 'Agentic RAG', '能自主规划检索步骤的 RAG。'),
 ('执行者－检查者', 'Actor-Critic', '一个执行、一个挑错，循环改进。'),
 ('NL2SQL', 'NL2SQL', '把自然语言转成数据库查询。'),
 ('Azure AI Tracing', 'Azure AI Tracing', '诊断工具调用过程的追踪服务。'),
 ('自我纠正', 'Self-correction', '发现答案不对就重查重评。'),
 ('元系统消息', 'Meta System Message', '让 LLM 帮忙生成系统提示的模板。'),
 ('最小权限', 'Least Privilege', '只给完成工作必需的权利。'),
 ('限流', 'Rate Limiting', '限制请求速度防资源过载。'),
 ('知识库投毒', 'Knowledge Poisoning', '往知识库掺假数据误导智能体。'),
 ('级联错误', 'Cascading Errors', '一个环节错引发连锁错误。'),
 ('审批关卡', 'APPROVE / REJECT', '运行中让人批准或拒绝关键点。'),
 ('任务分解', 'Task Decomposition', '把大目标切成可独立完成的小步骤。'),
 ('结构化输出', 'Structured Output', '统一格式的 JSON，便于程序解析。'),
 ('pydantic', 'pydantic', '用 Python 类定义结构化数据格式。'),
 ('Magentic One', 'Magentic One', '微软研究的通用多智能体系统。'),
 ('群聊', 'Group Chat', '多个智能体在群里讨论协作。'),
 ('任务交接', 'Hand-off', '把任务从一个智能体移交给另一个。'),
 ('协同过滤', 'Filtering', '多个专家智能体共同筛选结果。'),
 ('元认知', 'Metacognition', '思考思维，自我觉察与调节。'),
 ('个性／工具／技能', 'Personality/Tools/Skills', '课程智能体的三个组成。'),
 ('纠错 RAG', 'Corrective RAG', '发现检索不好就重新查、重新评估。'),
 ('可观测性', 'Observability', '从外部指标看清内部运行状态。'),
 ('跟踪与跨度', 'Trace / Span', '完整任务记录与其中每个独立步骤。'),
 ('OpenTelemetry', 'OTel', '监控数据采集的行业标准。'),
 ('离线评估', 'Offline Evaluation', '上线前用测试集先考一遍。'),
 ('在线监控', 'Online Monitoring', '上线后看真实延迟、成本与错误。'),
 ('小语言模型', 'SLM', '小而快、能在本地跑的语言模型。'),
 ('MCP', 'Model Context Protocol', '连接 AI 与外部工具的开放标准。'),
 ('A2A', 'Agent-to-Agent', '不同智能体之间协作的协议。'),
 ('NLWeb', 'Natural Language Web', '给网站加自然语言问答界面。'),
 ('上下文工程', 'Context Engineering', '动态挑选、压缩、隔离上下文信息。'),
 ('上下文中毒', 'Context Poisoning', '错误信息混入上下文。'),
 ('Agent Scratchpad', 'Agent Scratchpad', '智能体的草稿便签。'),
 ('AgentSession', 'AgentSession', 'MAF 的短期会话，重启不保存。'),
 ('Mem0', 'Mem0', '给智能体加长期记忆的开源层。'),
 ('Cognee', 'Cognee', '向量＋知识图谱的双存储记忆方案。'),
 ('情节记忆', 'Episodic Memory', '记住做过哪些步骤，包括失败的。'),
 ('MAF 工作流', 'MAF Workflow', '执行器、边、事件组成的可暂停流程。'),
 ('计算机使用代理', 'CUA', '像人一样操作浏览器的智能体。'),
 ('Browser-Use', 'Browser-Use', '驱动浏览器做开放式导航的库。'),
 ('Playwright', 'Playwright', '浏览器自动化控制工具。'),
 ('CDP', 'Chrome DevTools Protocol', '共享浏览器会话的调试协议。'),
 ('Pydantic', 'Pydantic', '提取结构化结果的 Python 库。'),
 ('Foundry 部署', 'Foundry Deployment', '把智能体发布到 Foundry 平台。'),
 ('模型路由', 'Model Router', '按任务难度选合适模型以省钱。'),
 ('RBAC', 'RBAC', '按角色控制访问权限。'),
 ('Foundry Local', 'Foundry Local', '在本机下载并运行模型。'),
 ('Qwen', 'Qwen', '支持函数调用的开源模型系列。'),
 ('Chroma', 'Chroma', '嵌入式向量数据库，可做本地 RAG。'),
 ('混合架构', 'Hybrid Architecture', '简单敏感任务本地跑，难任务上云。'),
 ('加密回执', 'Cryptographic Receipt', '对智能体操作做数字签名的记录。'),
 ('Ed25519', 'Ed25519', '回执使用的数字签名算法。'),
 ('JCS', 'RFC 8785', '让 JSON 编码规范化以便稳定验签。'),
 ('SHA-256', 'SHA-256', '把参数与结果压成固定长度摘要。'),
 ('哈希链', 'Hash Chain', '每条回执链上一条的哈希。'),
 ('JWK Set', 'JWK Set', '存放验证公钥的标准格式。'),
 ('透明日志', 'Transparency Log', '外部可审计的只追加日志。'),
 ('20/80 骨架', '20/80 Scaffolding', '课程里讲：模型只占生产系统约 20%。'),
]
rows = '\n'.join('        <tr><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in GLOSS)
gloss_new = ('<section class="lesson" id="gloss">\n  <div class="lesson-head">\n'
             '    <span class="lesson-num">附录</span>\n'
             '    <div><h2>术语速查表：一张表看懂所有黑话<span class="lesson-tag">收藏</span></h2>'
             '<p class="lesson-sub">忘了哪个词，回来查。</p></div>\n  </div>\n\n'
             '  <div class="tbl-wrap">\n    <table>\n      <thead><tr><th>中文</th><th>英文</th><th>大白话</th></tr></thead>\n'
             '      <tbody>\n' + rows + '\n      </tbody>\n    </table>\n  </div>\n'
             '</section>')
a = s.index('<section class="lesson" id="gloss">')
b = s.index('</section>', a) + len('</section>')
s = s[:a] + gloss_new + s[b:]

# ---------- 7. 题库 ----------
quiz_items = []
for i, lv in enumerate(LESSONS):
    m = re.search(r'<div class="quiz" data-quiz="\d+">(.*?)</div><!-- src:', lv, re.S)
    if not m:
        continue
    chunk = m.group(1)
    qm = re.search(r'<div class="quiz-q"><span class="quiz-n">[^<]*</span>(.*?)</div>', chunk, re.S)
    opts = re.findall(r'data-i="\d+">[A-D]\. ([^<]*)</button>', chunk)
    exp = re.search(r'<div class="quiz-exp"[^>]*>(.*?)</div>', chunk, re.S)
    srcm = re.search(r'<!-- src:([^ ]+) -->', lv)
    if not (qm and len(opts) == 4 and exp):
        print('WARN quiz parse fail at', i)
        continue
    qq = re.sub('<[^>]+>', '', qm.group(1)).strip()
    e = re.sub('<[^>]+>', '', exp.group(1)).strip()
    quiz_items.append({'q': qq, 'o': opts, 'a': ANSWERS[i % len(ANSWERS)],
                       'e': e, 's': (srcm.group(1) if srcm else '课程自测')})

boards2 = {}
for i, item in enumerate(quiz_items):
    key = 'board%d' % (i // 5 + 1)
    boards2.setdefault(key, {'chapters': [], 'items': []})
    boards2[key]['chapters'].append(i)
    boards2[key]['items'].append(item)
boards = {}
for bname, items in [('board1', CH1), ('board2', CH2), ('board3', CH3)]:
    boards.setdefault(bname, {'chapters': [], 'items': []})
    boards[bname]['items'].extend(items)
extra_mix = CH1[:5] + CH2[:6] + CH3[:6]
boards.setdefault('board4', {'chapters': [], 'items': []})['items'].extend(extra_mix)
for k, v in boards2.items():
    v['chapters'] = sorted(set(v['chapters']))
    if k in boards:
        boards[k]['chapters'] = v['chapters'] + boards[k]['chapters']
        boards[k]['items'] = v['items'] + boards[k]['items']
    else:
        boards[k] = v

# 重排补充题选项，让整体答案分布均匀
_target = [1, 2, 0, 3, 2, 0, 3, 1, 0, 3, 1, 2, 3, 1, 2, 0]
for _bi, (_bk, _bv) in enumerate(sorted(boards.items())):
    for _ii, _q in enumerate(_bv['items']):
        if _ii < 5:
            continue
        _want = _target[(_bi * 5 + _ii) % len(_target)]
        if _q['a'] == _want:
            continue
        _corr = _q['o'][_q['a']]
        _rest = [o for j, o in enumerate(_q['o']) if j != _q['a']]
        _new, _ri = [], 0
        for _j in range(4):
            if _j == _want: _new.append(_corr)
            else: _new.append(_rest[_ri]); _ri += 1
        _q['o'] = _new
        _q['a'] = _want

bank = 'var QUIZ_BANK=' + json.dumps(boards, ensure_ascii=False, separators=(',', ':')) + ';'
s = re.sub(r'var QUIZ_BANK=\{.*?\};\n', lambda m: bank + '\n', s, count=1, flags=re.S)

# ---------- 8. 品牌口径（清理共享骨架里前作的所有品牌痕迹）----------
brand_repl = {
 'Anthropic 教你造 AI Agent': SHORT,
 'Anthropic FDE教你在大厂落地 AI 智能体': SHORT,
 'Anthropic 工程师教你落地 AI Agent': SHORT,
 'Anthropic FDE 团队实战手册中文图解版': '微软AI 智能体 中文图解版',
 'Anthropic 教你<br>': '微软教你<br>',
 '造 AI Agent': '学 AI 智能体',
 '看懂大厂落地 AI': '看懂 AI 智能体',
 '大厂怎么落地 AI': 'AI 智能体 怎么落地',
 'FDE 预备役': 'AI 智能体 入门',
 'Agent 架构师预备役': 'AI 智能体 入门',
 '满分！你已经摸到 FDE 的门了': '满分！你已经摸到AI 智能体 的门了',
 '满分！你已经摸到 Agent 架构师的门了': '满分！你已经摸到AI 智能体 的门了',
 '段位：FDE 预备役': '段位：AI 智能体 入门',
 '段位：Agent 架构师预备役': '段位：AI 智能体 入门',
 '我看到你在读《Anthropic FDE教你在大厂落地 AI 智能体》': '我看到你在读《微软教你造 AI 智能体》',
 '我看到你在读《Anthropic 教你造 AI Agent》': '我看到你在读《微软教你造 AI 智能体》',
 '我看到你在读《Anthropic大企业AI落地指南》': '我看到你在读《微软教你造 AI 智能体》',
 '我看到你在读《硅谷大牛教你做 AI Evals》': '我看到你在读《微软教你造 AI 智能体》',
 '我看到你在读《fast.ai 创始人教你深度学习》': '我看到你在读《微软教你造 AI 智能体》',
 "'Anthropic FDE 团队'": "'微软'",
 "'Anthropic'": "'微软'",
 "'fast.ai'": "'微软'",
 '你距离Anthropic团队更近了': '你离AI 智能体 入门更近了',
 '你离 Agent 架构师更近了': '你离AI 智能体 入门更近了',
 '你离 Evals 内行更近了': '你离AI 智能体 入门更近了',
 '你离深度学习入门更近了': '你离AI 智能体 入门更近了',
 'class="wm" aria-hidden="true">Anthropic FDE · 大厂落地 AI 智能体': 'class="wm" aria-hidden="true">微软 · AI 智能体 入门',
 'class="wm" aria-hidden="true">Anthropic · Building Effective Agents': 'class="wm" aria-hidden="true">微软 · AI 智能体 入门',
 'class="wm" aria-hidden="true">Hamel · AI Evals FAQ': 'class="wm" aria-hidden="true">微软 · AI 智能体 入门',
 '内容原作：fast.ai《Practical Deep Learning for Coders》': '内容原作：微软《AI Agents for Beginners》',
 '内容原作：Google 微软《Building Reliable AI Agents with Gemini Neon 4》。本页为中文零基础图解改写版，按学习逻辑重新编排、补充白话解释与原创示意图，非逐字翻译。':
   '内容原作：微软《AI Agents for Beginners》（Microsoft Cloud Advocates）。本页基于官方中文课程内容改编，按零基础学习逻辑重组为 14 课，补充白话解释与原创示意图，非逐字翻译。',
 'https://github.com/laowang-ai-xbb/anthropic-fde-agent-field-guide': 'https://github.com/laowang-ai-xbb/ms-agents-illustrated-zh',
 'https://github.com/laowang-ai-xbb/effective-agents-illustrated': 'https://github.com/laowang-ai-xbb/ms-agents-illustrated-zh',
 'https://github.com/laowang-ai-xbb/evals-illustrated': 'https://github.com/laowang-ai-xbb/ms-agents-illustrated-zh',
 'https://github.com/laowang-ai-xbb/fastai-illustrated-zh': 'https://github.com/laowang-ai-xbb/ms-agents-illustrated-zh',
 'AI Agent,Building Effective Agents,Anthropic,工作流,提示词链,路由,并行,调度者,评估循环,ACI,工具设计,零基础图解教程':
     '微软,AI智能体,Agent,MAF,Foundry,工具调用,多智能体,MCP,上下文工程,零基础图解教程',
 'fast.ai,深度学习,Practical Deep Learning,Jeremy Howard,迁移学习,梯度下降,CNN,零基础图解教程':
     '微软,AI智能体,Agent,MAF,Foundry,工具调用,多智能体,MCP,上下文工程,零基础图解教程',
 'AI Evals FAQ 中文图解版': '微软AI 智能体 中文图解版',
 'fast.ai 深度学习中文图解版': '微软AI 智能体 中文图解版',
 'AI Evals 图解课': 'AI 智能体 图解课',
 'fast.ai 图解课': 'AI 智能体 图解课',
 'Evals 内行': 'AI 智能体 入门',
 '看懂 AI Evals': '看懂 AI 智能体',
 '我看懂了 AI Evals': '我看懂了AI 智能体',
 '· AI Evals 图解课': '· AI 智能体 图解课',
 '· Anthropic 造 Agent 图解课': '· AI 智能体 图解课',
 '· fast.ai 图解课': '· AI 智能体 图解课',
}
for _old, _new in brand_repl.items():
    s = s.replace(_old, _new)

# ---------- 8a. 共享骨架里的 Google/Gemini/Agent 残留：全量清洗 ----------
# BASE 是最早的 Google 版教程，交互 JS / 证书 / 分享文案里仍有大量旧品牌字符串。
# 之前四套教程是逐级继承（Google→Anthropic→Agents→Evals），各自只清洗上一层；
# fast.ai 直接继承 Google 版，必须在这里一次性清干净。
s = re.sub(r'\s*<details><summary>原作参考资料（8 个视频来源）</summary>.*?</details>',
           '', s, count=1, flags=re.S)
s = s.replace('内容原作：Google 微软《Building Reliable AI Agents with Gemini Neon 4》。本页为中文零基础图解改写版，按学习逻辑重新编排、补充白话解释与原创示意图，非逐字翻译。',
              '内容原作：fast.ai《Practical Deep Learning for Coders》（Jeremy Howard & Rachel Thomas）。本页为中文零基础图解改写版，按学习逻辑重新编排、补充白话解释与原创示意图，非逐字翻译。')
# h1 innerHTML 彩蛋（注意：这里原字符串是普通双引号 class="grad"，旧正则多转义了一层导致从未命中）
s = re.sub(r"h1\.innerHTML='[^']*<br><span class=\"grad\">[^']*</span>';",
           "h1.innerHTML='fast.ai 创始人教你<br><span class=\"grad\">零基础深度学习</span>';", s, count=1)
_google_copy = [
 ('Google 微软教你造AI 智能体', SHORT),
 ('教你造AI 智能体', '学 AI 智能体'),
 ('造AI 智能体', '学 AI 智能体'),
 ('🎯 目标：从 0 到能设计可靠智能体', '🎯 目标：从 0 到看懂 AI 智能体 落地'),
 ('🏆 优秀！你已经掌握了可靠智能体的核心框架。', '🏆 优秀！你已经掌握了AI 智能体 的核心框架。'),
 ("title:'我的 AI 智能体学习笔记'", "title:'我的AI 智能体 学习笔记'"),
 ("title:'教你造AI 智能体 · '+courseName(id)", "title:'学 AI 智能体 · '+courseName(id)"),
 ('/* ===== 段位证书：Canvas 绘制（微软风格）+ 三出口 ===== */',
  '/* ===== 段位证书：Canvas 绘制（微软风格）+ 三出口 ===== */'),
 ('/* 顶部 Google 四色条 */', '/* 顶部微软科技蓝条 */'),
 ("ctx.fillText('Google 微软',W/2,235);", "ctx.fillText('微软AI 智能体',W/2,235);"),
 ("ctx.fillText('fast.ai 图解课',W/2,235);", "ctx.fillText('微软AI 智能体',W/2,235);"),
 ("ctx.fillText('教你造AI 智能体',W/2,305);", "ctx.fillText('玩转 AI 智能体',W/2,305);"),
 ("ctx.fillText('零基础深度学习',W/2,305);", "ctx.fillText('玩转 AI 智能体',W/2,305);"),
 ("ctx.fillText('AI 智能体',W/2,580);", "ctx.fillText('AI 智能体',W/2,580);"),
 ("ctx.fillText('深度学习',W/2,580);", "ctx.fillText('AI 智能体',W/2,580);"),
 ("title:'我学会造了 AI 智能体'", "title:'我学会了AI 智能体'"),
 ('学会造 AI 智能体', '学会AI 智能体'),
 ('满分 19/19！', '满分 14/14！'),
 ('满分！可以去应聘 Google 了 😎', '满分！你已经摸到AI 智能体 的门了 🎓'),
 ('/* Google 品牌四色 + Gemini 渐变（产品身份色） */', '/* 微软科技蓝（品牌色） */'),
 ('（中性 Google 蓝）', '（中性科技蓝）'),
 ('/* 认证卡（Google 风） */', '/* 认证卡（微软风） */'),
 ("{min:0, name:'入门学徒', sub:'Agent Novice'}", "{min:0, name:'AI 智能体 入门', sub:'AI 智能体 Beginner'}"),
 ("{min:0, name:'深度学习入门', sub:'DL Beginner'}", "{min:0, name:'AI 智能体 入门', sub:'AI 智能体 Beginner'}"),
 ("{min:12, name:'架构学徒', sub:'Agent Apprentice'}", "{min:8, name:'工具应用手', sub:'Tool Builder'}"),
 ("{min:8, name:'模型调参手', sub:'Model Tuner'}", "{min:8, name:'工具应用手', sub:'Tool Builder'}"),
 ("{min:16, name:'可靠智能体工程师', sub:'Reliable Agent Engineer'}", "{min:11, name:'AI 智能体 实践者', sub:'AI 智能体 Practitioner'}"),
 ("{min:11, name:'深度学习实践者', sub:'DL Practitioner'}", "{min:11, name:'AI 智能体 实践者', sub:'AI 智能体 Practitioner'}"),
 ("{min:19, name:'Google 预备役', sub:'Google Ready'}", "{min:14, name:'微软 AI 智能体 毕业生', sub:'AI 智能体 Graduate'}"),
 ("{min:14, name:'fast.ai 毕业生', sub:'fast.ai Graduate'}", "{min:14, name:'微软 AI 智能体 毕业生', sub:'AI 智能体 Graduate'}"),
]
for _og, _ng in _google_copy:
    s = s.replace(_og, _ng)

# var TERMS：换成 fast.ai 专用术语词典（与正文术语表同源）
_fast_terms = {}
for _zh, _en, _df in GLOSS:
    _fast_terms[_zh] = {'en': _en, 'df': _df}
_terms_js = 'var TERMS=' + json.dumps(_fast_terms, ensure_ascii=False, separators=(',', ':')) + ';'
s = re.sub(r'var TERMS=\{.*?\};\n', lambda m: _terms_js + '\n', s, count=1, flags=re.S)
# 证书署名与画布署名
s = s.replace("ctx.fillText('Anthropic 工程师',W/2,235);", "ctx.fillText('微软AI 智能体',W/2,235);")
s = s.replace("ctx.fillText('AI Evals 图解课',W/2,235);", "ctx.fillText('fast.ai 图解课',W/2,235);")
s = s.replace("ctx.fillText('微软实战手册中文图解版 · 已在 GitHub 开源',W/2+25,", "ctx.fillText('微软AI 智能体 中文图解版 · 已在 GitHub 开源',W/2+25,")
s = s.replace('造 AI Agent', '学 AI 智能体').replace('大厂怎么落地 AI', 'AI 智能体 怎么落地')
s = s.replace('做 AI Evals', '学 AI 智能体')
# 品牌标记 svg：换成一个「闪电学习」标记
_FAST_MARK = '<svg viewBox="0 0 24 24" width="19" height="19" aria-hidden="true" focusable="false"><rect x="2" y="2" width="9" height="9" rx="2" fill="currentColor"/><rect x="13" y="2" width="9" height="9" rx="2" fill="#6CB6F3"/><rect x="2" y="13" width="9" height="9" rx="2" fill="#7A5AF8"/><rect x="13" y="13" width="9" height="9" rx="2" fill="#0CA5A0"/></svg>'
s = s.replace('<span class="dot">✦</span>', '<span class="dot">' + _FAST_MARK + '</span>')
s = s.replace('<a href="#gloss"><span class="n">★</span>', '<a href="#gloss"><span class="n">Aa</span>')
s = s.replace('<a href="#exams"><span class="n">✎</span>', '<a href="#exams"><span class="n">?</span>')
s = s.replace('<div class="cert-star" aria-hidden="true">✦</div>', '<div class="cert-star" aria-hidden="true">M</div>')
s = s.replace('<div class="cert-star" aria-hidden="true">A</div>', '<div class="cert-star" aria-hidden="true">M</div>')
s = s.replace('<div class="cert-star" aria-hidden="true">E</div>', '<div class="cert-star" aria-hidden="true">M</div>')
s = s.replace('✦ 满分 · 金卡 ✦', '满分 · 金卡')
s = s.replace('段位：我学会玩转了AI 智能体', '段位：AI 智能体 入门')

# ---------- 8b. 配色：科技蓝 + 深墨蓝，与科技蓝/科技蓝彻底分离 ----------
_THEME_COLORS = {
    '#D97757': '#6D5AE0', '#B85C3C': '#4A38B8', '#C8643F': '#6D5AE0',
    '#E08A6B': '#A99AF0', '#A8556B': '#D9466A', '#B9382E': '#7E1743',
    '#D9A441': '#1597A6', '#5E8C6A': '#1E9E6A', '#F0EEE6': '#F7F9FC',
    '#191919': '#101828', '#5C5A55': '#475467', '#8A8780': '#667085',
    '#E3DFD5': '#D6E0EE', '#F7EDE6': '#F0EDFF', '#FBEDE6': '#F0EDFF',
    '#8B3E20': '#33268C', '#B9B2A4': '#98A2B3', '#6B675F': '#56607F',
    '#4A4841': '#33415C', '#DCD7CB': '#E6E9F0', '#F7F5F0': '#F7F9FC',
    '#F2EFE7': '#EDF3FC', '#1F1E1B': '#0B1220', '#282622': '#131B2E',
    '#B8B4AA': '#B5C0D4', '#3A3731': '#2A3750', '#3A2B24': '#16294A',
    '#E8E0FF': '#D6E6FF', '#174ea6': '#0B7D70', '#f5f9ff': '#F5F9FF',
    '#FAF8F3': '#F7F9FC', '#FBF2DE': '#F2EEFF', '#FAF2DE': '#F2EEFF',
    '#EEF3EC': '#E8F8EF', '#A04335': '#7E1743', '#C25B4B': '#D9466A',
    '#F9EAE6': '#FDECEC', '#7C3227': '#33268C', '#A97A22': '#0B6E7A',
    '#C99A3C': '#1597A6', '#77591A': '#93370D', '#6F8F79': '#22B07E',
    '#4E6E58': '#0E7A55', '#3C5944': '#0A5E42', '#B08A5A': '#22B5C4',
    '#8A6A3F': '#0E7490', '#6B4F2E': '#155E75', '#F5F0E6': '#ECFEFF',
    '#B07C6E': '#7A5AF8', '#8F5C50': '#6941C6', '#F7EBE7': '#F4F3FF',
    '#704237': '#5925DC', '#A9A297': '#98A2B3', '#777169': '#667085',
    '#F2F0EA': '#F2F4F7',
    # Evals 科技蓝系（若 BASE 含残留）
    '#155EEF': '#6D5AE0', '#0E7490': '#4A38B8', '#84ADFF': '#A99AF0',
    '#06B6D4': '#22B5C4', '#D92D20': '#D9466A', '#1597A6': '#1597A6',
    '#039855': '#1E9E6A', '#ECFEFF': '#E8F8EF', '#EAF1FF': '#F0EDFF',
    '#101828': '#101828', '#0B4A6F': '#33268C',
    # Google 证书/按钮遗留色（大写十六进制、四色条、网格线）——证书 Canvas 不受 CSS 覆盖
    '#174EA6': '#4A38B8', '#4285F4': '#6D5AE0', '#9B72CB': '#1597A6',
    '#EA4335': '#D9466A', '#FBBC04': '#1597A6', '#34A853': '#1E9E6A',
    '#202124': '#101828', '#5f6368': '#475467', '#dadce0': '#D6E0EE',
    '#1e8e3e': '#1E9E6A', '#81c995': '#22B5C4',
}
for _old_color, _new_color in _THEME_COLORS.items():
    s = s.replace(_old_color, _new_color)

_FLUENT_OVERRIDE = {"#6D5AE0": "#0F6CBD", "#4A38B8": "#084A8C", "#A99AF0": "#6CB6F3", "#1597A6": "#0CA5A0", "#0B6E7A": "#087A76", "#E4F8FA": "#E4F8F7", "#0A525C": "#075C59", "#1E9E6A": "#107C10", "#0E6F49": "#0B5E0B", "#E8F8F0": "#E7F6E7", "#0B5C3A": "#075C07", "#B14BC8": "#7A5AF8", "#8A2BA0": "#5638B0", "#F9ECFC": "#F1EDFF", "#6C1E80": "#3D2785", "#E8A317": "#F2A93B", "#A97400": "#B47400", "#FFF6E2": "#FFF6E4", "#22B5C4": "#0CA5A0", "#22B07E": "#107C10", "#0E7A55": "#0B5E0B", "#0A5E42": "#075C07", "#155EEF": "#0F6CBD", "#0E7490": "#0CA5A0", "#84ADFF": "#6CB6F3", "#06B6D4": "#0CA5A0", "#D92D20": "#D9466A", "#ECFEFF": "#E4F8F7", "#EAF1FF": "#EAF3FC", "#174EA6": "#084A8C", "#4285F4": "#0F6CBD", "#9B72CB": "#7A5AF8", "#EA4335": "#D9466A", "#FBBC04": "#F2A93B", "#34A853": "#107C10", "#1e8e3e": "#107C10", "#81c995": "#0CA5A0", "#101828": "#0B1420", "#33415C": "#334155", "#475467": "#5B697F", "#56607F": "#607086", "#D6E0EE": "#D8E6F2", "#F7F9FC": "#F5F8FC", "#98A2B3": "#A9B7C9", "#FF2442": "#D9466A"}
for _old_color, _new_color in _FLUENT_OVERRIDE.items():
    s = s.replace(_old_color, _new_color)
s = s.replace('47,111,237', '15,108,205')
s = s.replace('47,111,237', '15,108,205')
s = s.replace('47,111,237', '15,108,205')
s = s.replace('rgba(240,238,230,.96)', 'rgba(247,249,252,.96)')
s = s.replace('rgba(243,246,251,.96)', 'rgba(247,249,252,.96)')
s = s.replace('rgba(31,30,27,.96)', 'rgba(11,18,32,.96)')
s = s.replace('科技蓝', '科技蓝').replace('科技蓝', '科技蓝').replace('AI 质量实验室', '微软课堂')
s = s.replace('质量实验室色系', '微软课堂色系')

_FAST_CSS = '''
/* ---------- 微软课堂：暖金点缀、深墨蓝墨迹、课堂笔记本质感 ---------- */
body{
  background-image:radial-gradient(rgba(109,90,224,.07) 1px,transparent 1px);
  background-size:26px 26px;
}
html[data-theme="dark"] body{
  background-image:radial-gradient(rgba(108,182,243,.08) 1px,transparent 1px);
}
.brand .logo .dot{border-radius:9px;background:var(--brandgrad)}
.hero .tag,.hero .meta span{border-radius:9px;letter-spacing:.02em}
.hero-stats b{font-family:ui-monospace,"Cascadia Mono","SFMono-Regular",Consolas,monospace!important}
.hero-stats>*,.readme .card,.oneline{border-radius:13px}
.hero-sign{border-radius:14px}
html[data-theme="dark"] .cert-card h3{color:var(--ink)}
'''
_FLUENT_CSS = '''
/* ---------- 微软 Fluent 视觉统一：磁贴标记、亚克力卡片、Segoe UI ---------- */
body{font-family:"Segoe UI","Microsoft YaHei","PingFang SC",system-ui,sans-serif!important}
.brand .logo .dot{border-radius:9px!important}
.hero,.readme .card,.oneline,.cert-card,.lesson{
  border-radius:18px!important;
  box-shadow:0 8px 28px rgba(15,108,205,.07)!important;
}
.hero .tag,.hero .meta span,.lesson-num{border-radius:999px!important}
.lesson-num{background:var(--brandgrad)!important;color:#fff!important}
.hero h1 .grad{background:var(--brandgrad)!important;-webkit-background-clip:text!important;background-clip:text!important}
.cert-card{background-image:linear-gradient(135deg,rgba(15,108,205,.06),rgba(122,90,248,.05))!important}
html[data-theme="dark"] .lesson{background:rgba(13,32,58,.66)!important}
'''
_labs = s.rindex('</style>')
s = s[:_labs] + '\n' + _FLUENT_CSS + '\n' + s[_labs:]
s = s[:_labs] + '\n' + _FAST_CSS + '\n' + s[_labs:]

# ---------- 8c. 移动端竖版图解 ----------
import re as _re2
s = _re2.sub(r'\n?<figure class="mobile-only".*?</figure>', '', s, flags=_re2.S)
_figs = _re2.findall(r'<figure aria-label=.*?</figure>', s, _re2.S)
print('mobile figures generated:', len(_figs))
for _i, _fig in enumerate(_figs, 1):
    _mf = make_mobile_figure(_fig, _i)
    if _mf:
        s = s.replace(_fig, _fig + '\n' + _mf, 1)

_MOBILE_CSS = '''
/* ---------- 图解双版本：PC 横版 / 手机竖版 ---------- */
figure.mobile-only{display:none}
@media (max-width:640px){
  figure:not(.mobile-only){display:none}
  figure.mobile-only{display:block}
  .diagram{overflow:visible!important}
  .diagram .wm+svg{min-width:0!important;width:100%!important;height:auto!important}
  .diagram svg{width:100%!important;height:auto!important;max-width:100%!important}
}
'''
_l2 = s.rindex('</style>')
s = s[:_l2] + '\n' + _MOBILE_CSS + '\n' + s[_l2:]

# ---------- 9. 无障碍课程地图 ----------
s = re.sub(r'(<nav data-a11y-map[^>]*>).*?(</nav>)',
           lambda m: m.group(1) + ''.join('<a href="#c%d">第%d课</a>' % (i, i) for i in range(14)) +
           '<a href="#gloss">术语表</a><a href="#exams">章节测试</a><a href="#finalexam">全书测试</a>' + m.group(2),
           s, count=1, flags=re.S)

# ---------- 10. 证书画布口径 ----------

# ---------- 11. 头像内嵌 + 遗留符号 / 旧仓库链接 ----------
import base64
_av = os.path.join(os.path.dirname(ROOT), 'avatar.png')
with open(_av, 'rb') as _f:
    _avb64 = 'data:image/png;base64,' + base64.b64encode(_f.read()).decode('ascii')
s = s.replace('src="./avatar.png"', 'src="' + _avb64 + '"')
s = s.replace('https://github.com/laowang-ai-xbb/ai-agent-visual-playbook',
              'https://github.com/laowang-ai-xbb/ms-agents-illustrated-zh')
s = s.replace('✦', '◆').replace('★', '♥').replace('☆', '♡')

# ---------- 12. 最终残留清理（前作 og/comment/h1 彩蛋）----------
s = s.replace('14 节中文图解课，把微软 AI 智能体入门课讲成零基础也能懂的指南。',
              '14 节中文图解课，把微软AI 智能体 入门课讲成零基础也能懂的指南。')
s = s.replace('微软的一本 20 章的英文实战手册，拆', '微软官方的一本AI 智能体 实战手册，拆')

s = s.replace('==================== 正文：fast.ai 深度学习 ====================',
              '==================== 正文：微软AI 智能体 ====================')
s = s.replace("h1.innerHTML='fast.ai 创始人教你<br><span class=\"grad\">零基础深度学习</span>';",
              "h1.innerHTML='微软教你造<br><span class=\"grad\">AI 智能体</span>';")

# ---------- 13. 共享骨架旧品牌彻底清理（Google / Gemini / 旧课名）----------
s = s.replace('--gemini', '--brandgrad')
s = s.replace('Google 微软', '微软')
s = s.replace('Google Gemini', '微软')
s = s.replace('Google', '微软')
s = s.replace('谷歌', '微软')
s = s.replace('Gemini', '微软')
s = s.replace('微软 AI 智能体 毕业生', '微软 Agent 毕业生')
s = s.replace('你摸到AI 智能体 的门了', '你摸到 AI 智能体的门了')
s = s.replace('微软AI 智能体', '微软 AI 智能体')
s = s.replace('造AI 智能体', '造 AI 智能体')
s = s.replace('学AI 智能体', '学 AI 智能体')
s = s.replace('class="cert-star" aria-hidden="true">M<', 'class="cert-star" aria-hidden="true">A<')
s = s.replace('内容原作：微软 团队《Building Reliable AI Agents with 微软 Neon 4》。本页为中文零基础图解改写版，按学习逻辑重新编排、补充白话解释与原创示意图，非逐字翻译。',
              '内容原作：微软《AI Agents for Beginners》（Microsoft Cloud Advocates）。本页基于官方中文课程内容改编，按零基础学习逻辑重组为 14 课，补充白话解释与原创示意图，非逐字翻译。')
s = s.replace('微软 · AI 智能体 入门', '微软 · AI 智能体入门')
s = s.replace('微软AI 智能体 中文图解版', '微软 AI 智能体中文图解版')

s = s.replace('原文', '课程')

io.open(OUT, 'w', encoding='utf-8').write(s)
print('OUT:', OUT)
print('size:', len(s), 'bytes (was', orig, ')')
print('lessons:', len(LESSONS), 'quiz items:', len(quiz_items), 'gloss:', len(GLOSS))
print('boards:', {k: len(v['items']) for k, v in boards.items()})
