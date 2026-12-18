# -*- coding: utf-8 -*-
"""微软公开课中文图解版：Fluent 风格图标与封面生成器。

用法：
  python ms-research/make_microsoft_assets.py genai
  python ms-research/make_microsoft_assets.py agents

设计原则：
- 主色统一使用微软 Fluent 蓝 #0F6CBD，辅以青绿/紫色做课程区分。
- 符号使用抽象 2x2 磁贴，不复制微软官方四色 Windows 标志。
- 课程专属图形：GenAI = 分词→提示→模型→应用；Agents = 感知→规划→工具→执行→记忆。
"""
import math
import os
import sys
import zipfile

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FONT_CN = 'C:/Windows/Fonts/Noto Sans SC Medium (TrueType).otf'
FONT_CN_L = 'C:/Windows/Fonts/Noto Sans SC Light (TrueType).otf'
FONT_SE = 'C:/Windows/Fonts/seguisb.ttf'
FONT_SE_R = 'C:/Windows/Fonts/segoeui.ttf'
FONT_MONO = 'C:/Windows/Fonts/consola.ttf'

CFG = {
    'genai': {
        'dir': 'msgenai-core',
        'primary': (15, 108, 205),
        'primary_d': (8, 66, 140),
        'accent': (122, 90, 248),
        'accent2': (12, 165, 160),
        'deep': (7, 30, 62),
        'deep2': (12, 58, 108),
        'paper': (245, 248, 252),
        'title1': '微软生成式 AI',
        'title2': '零基础图解教程',
        'en': 'Generative AI for Beginners',
        'kicker': '微软官方公开课 · 中文图解版',
        'hero': '从大模型到应用，一次讲透',
        'sub': '基于官方 22 课重组为 14 节，看懂 AI 怎么“说话”、怎么做事',
        'stats': [('22 课', '官方课程'), ('14 节', '中文图解'), ('52 张', '术语卡')],
        'steps': [
            ('01', '看懂原理', 'Token、大模型与提示'),
            ('02', '学会方法', '提示工程、RAG、函数调用'),
            ('03', '做出应用', '文本、搜索、图像与智能体'),
        ],
        'bottom': '从看懂 AI 到做出 AI 应用',
        'badges': ['14 节课', '52 张术语卡', '双端图解'],
        'zip': '微软GenAI-icon与封面.zip',
        'icon_dark': '图标-微软GenAI-星芒-深色.png',
        'icon_blue': '图标-微软GenAI-星芒-蓝色.png',
        'cover_a': '封面-微软GenAI-A-大厂亲授.png',
        'cover_b': '封面-微软GenAI-B-零基础也能学.png',
    },
    'agents': {
        'dir': 'msagents-core',
        'primary': (15, 108, 205),
        'primary_d': (8, 66, 140),
        'accent': (12, 165, 160),
        'accent2': (122, 90, 248),
        'deep': (6, 28, 58),
        'deep2': (10, 66, 120),
        'paper': (245, 248, 252),
        'title1': '微软 AI 智能体',
        'title2': '从会聊天到会办事',
        'en': 'AI Agents for Beginners',
        'kicker': '微软官方公开课 · 中文图解版',
        'hero': '给大模型装上记忆和工具',
        'sub': '基于官方 19 课重组为 14 节，看懂智能体怎么查、怎么订、怎么上线',
        'stats': [('19 课', '官方课程'), ('14 节', '中文图解'), ('86 张', '术语卡')],
        'steps': [
            ('01', '认识智能体', '环境、传感器与执行器'),
            ('02', '学会协作', '工具、规划、多智能体'),
            ('03', '放心上线', '记忆、部署与安全'),
        ],
        'bottom': '让 AI 不只回答，还能真正行动',
        'badges': ['14 节课', '86 张术语卡', '双端图解'],
        'zip': '微软Agent-icon与封面.zip',
        'icon_dark': '图标-微软Agent-星芒-深色.png',
        'icon_blue': '图标-微软Agent-星芒-蓝色.png',
        'cover_a': '封面-微软Agent-A-大厂亲授.png',
        'cover_b': '封面-微软Agent-B-零基础也能学.png',
    },
}


def font(path, size):
    try:
        return ImageFont.truetype(path, int(size))
    except Exception:
        return ImageFont.truetype(FONT_SE_R, int(size))


def tw(d, text, f):
    box = d.textbbox((0, 0), text, font=f)
    return box[2] - box[0]


def gradient(w, h, c1, c2, vertical=True):
    im = Image.new('RGB', (w, h))
    d = ImageDraw.Draw(im)
    for i in range(h if vertical else w):
        t = i / max(1, (h if vertical else w) - 1)
        col = tuple(int(c1[k] + (c2[k] - c1[k]) * t) for k in range(3))
        if vertical:
            d.line((0, i, w, i), fill=col)
        else:
            d.line((i, 0, i, h), fill=col)
    return im


def gradient_diag(w, h, c1, c2):
    im = Image.new('RGB', (w, h))
    px = im.load()
    for y in range(h):
        for x in range(w):
            t = (x / w + y / h) / 2
            px[x, y] = tuple(int(c1[k] + (c2[k] - c1[k]) * t) for k in range(3))
    return im


def shadow_rect(im, box, radius, fill, shadow=(0, 0, 0, 70), offset=(0, 14), blur=22):
    x0, y0, x1, y1 = box
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle((x0 + offset[0], y0 + offset[1], x1 + offset[0], y1 + offset[1]),
                         radius=radius, fill=shadow)
    layer = layer.filter(ImageFilter.GaussianBlur(blur))
    im.alpha_composite(layer)
    ImageDraw.Draw(im).rounded_rectangle(box, radius=radius, fill=fill)


def gradient_round(im, box, radius, c1, c2, vertical=True):
    x0, y0, x1, y1 = [int(v) for v in box]
    g = gradient(x1 - x0, y1 - y0, c1, c2, vertical).convert('RGBA')
    mask = Image.new('L', g.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, g.size[0] - 1, g.size[1] - 1), radius=radius, fill=255)
    im.paste(g, (x0, y0), mask)


def tiles(d, cx, cy, size, colors, dark=False):
    gap = max(3, int(size * 0.07))
    s = int((size - gap) / 2)
    x0, y0 = int(cx - size / 2), int(cy - size / 2)
    for i, col in enumerate(colors):
        r, c = divmod(i, 2)
        x = x0 + c * (s + gap)
        y = y0 + r * (s + gap)
        d.rounded_rectangle((x, y, x + s, y + s), radius=int(s * 0.22), fill=col)


def spark(d, cx, cy, r, color):
    pts = [
        (cx, cy - r), (cx + r * 0.20, cy - r * 0.20), (cx + r, cy),
        (cx + r * 0.20, cy + r * 0.20), (cx, cy + r),
        (cx - r * 0.20, cy + r * 0.20), (cx - r, cy), (cx - r * 0.20, cy - r * 0.20),
    ]
    d.polygon(pts, fill=color)


def node_graph(d, cx, cy, r, colors):
    nodes = []
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        nodes.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    for i in range(5):
        d.line((nodes[i][0], nodes[i][1], nodes[(i + 1) % 5][0], nodes[(i + 1) % 5][1]),
               fill=(190, 214, 240), width=7)
    for i, (x, y) in enumerate(nodes):
        d.ellipse((x - 26, y - 26, x + 26, y + 26), fill=colors[i % len(colors)],
                  outline=(255, 255, 255), width=5)
    d.ellipse((cx - 44, cy - 44, cx + 44, cy + 44), fill=(255, 255, 255),
              outline=colors[0], width=8)
    d.text((cx, cy), 'AI', font=font(FONT_SE, 34), fill=colors[0], anchor='mm')


def footer(im, c, dark=True):
    W, H = im.size
    d = ImageDraw.Draw(im)
    fg = (255, 255, 255) if dark else c['deep']
    sub = (168, 196, 226) if dark else (91, 105, 129)
    y = H - 168
    d.line((96, y, W - 96, y), fill=(49, 82, 122) if dark else (214, 224, 238), width=2)
    tiles(d, 136, H - 106, 58, [c['primary'], c['accent'], (255, 255, 255, 170), c['accent2']], dark)
    d.text((186, H - 132), '微软官方公开课 · 中文图解版', font=font(FONT_CN, 35), fill=fg)
    d.text((186, H - 82), '老王AI瞎bb 改编 · 免费开源', font=font(FONT_CN, 25), fill=sub)
    repo = 'github.com/laowang-ai-xbb'
    f = font(FONT_MONO, 21)
    d.text((W - 96 - tw(d, repo, f), H - 90), repo, font=f, fill=sub)


def icon_a(c, product):
    S = 1024
    im = gradient_diag(S, S, c['deep'], c['primary_d']).convert('RGBA')
    shadow_rect(im, (92, 92, 932, 932), 190, (255, 255, 255, 248))
    ImageDraw.Draw(im).rounded_rectangle((132, 132, 892, 892), radius=152,
                                         outline=(219, 231, 245), width=4)
    d = ImageDraw.Draw(im)
    tiles(d, 280, 280, 150, [c['primary'], c['accent'], c['accent2'], (180, 210, 240)])
    if product == 'genai':
        spark(d, 520, 520, 250, c['primary'])
        spark(d, 520, 520, 120, c['accent'])
        d.rounded_rectangle((300, 760, 724, 866), radius=53, fill=c['primary_d'])
        d.text((512, 813), 'AI', font=font(FONT_SE, 62), fill=(255, 255, 255), anchor='mm')
    else:
        node_graph(d, 520, 520, 210, [c['primary'], c['accent'], c['accent2'], c['primary'], c['accent']])
        d.rounded_rectangle((280, 760, 744, 866), radius=53, fill=c['primary_d'])
        d.text((512, 813), 'AGENT', font=font(FONT_SE, 46), fill=(255, 255, 255), anchor='mm')
    out = os.path.join(ROOT, c['dir'], c['icon_dark'])
    im.convert('RGB').save(out, 'PNG', optimize=True)
    print('saved', out)
    return out


def icon_b(c, product):
    S = 1024
    im = gradient_diag(S, S, c['primary'], c['accent'] if product == 'agents' else c['accent2']).convert('RGBA')
    shadow_rect(im, (92, 92, 932, 932), 190, (255, 255, 255, 245))
    d = ImageDraw.Draw(im)
    tiles(d, 280, 280, 150, [c['primary'], c['accent'], c['accent2'], (180, 210, 240)])
    if product == 'genai':
        spark(d, 520, 520, 250, c['primary_d'])
        spark(d, 520, 520, 120, c['accent2'])
    else:
        node_graph(d, 520, 520, 210, [c['primary_d'], c['accent'], c['accent2'], c['primary'], c['accent']])
    out = os.path.join(ROOT, c['dir'], c['icon_blue'])
    im.convert('RGB').save(out, 'PNG', optimize=True)
    print('saved', out)
    return out


def hero_panel(d, c, product):
    im = d._image
    x, y, w, h = 96, 940, 1344, 510
    shadow_rect(im, (x, y, x + w, y + h), 34, (255, 255, 255, 246))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x, y, x + w, y + h), radius=34, outline=(213, 226, 240), width=3)
    d.text((x + 44, y + 40), 'COURSE MAP / 课程主线', font=font(FONT_CN, 27), fill=c['primary'])
    d.text((x + w - 44, y + 40), '14 LESSONS', font=font(FONT_SE_R, 27), fill=c['accent'],
           anchor='ra')
    d.line((x + 42, y + 92, x + w - 42, y + 92), fill=(222, 232, 242), width=2)
    if product == 'genai':
        labels = [('01', 'Token', '把文字切成小块'), ('02', 'Prompt', '把任务说清楚'),
                  ('03', 'Model', '大模型逐字预测'), ('04', 'App', '做成能用的应用')]
        colors = [c['primary'], c['accent2'], c['accent'], c['primary_d']]
    else:
        labels = [('01', '感知', '看懂环境'), ('02', '规划', '拆出步骤'),
                  ('03', '工具', '调用外部能力'), ('04', '执行', '记住并交付')]
        colors = [c['primary'], c['accent'], c['accent2'], c['primary_d']]
    for i, (no, t, s) in enumerate(labels):
        sx = x + 44 + i * 322
        d.rounded_rectangle((sx, y + 132, sx + 292, y + 438), radius=24,
                            fill=(245, 249, 253), outline=colors[i], width=3)
        d.rounded_rectangle((sx + 24, y + 156, sx + 96, y + 214), radius=14, fill=colors[i])
        d.text((sx + 60, y + 185), no, font=font(FONT_SE, 26), fill=(255, 255, 255), anchor='mm')
        d.text((sx + 24, y + 248), t, font=font(FONT_CN, 42), fill=c['deep'])
        d.text((sx + 24, y + 330), s, font=font(FONT_CN, 25), fill=(91, 105, 129))
        if i < 3:
            d.polygon([(sx + 300, y + 278), (sx + 320, y + 290), (sx + 300, y + 302)], fill=colors[i])
    d.text((x + 44, y + 470), c['hero'], font=font(FONT_CN, 27), fill=(75, 92, 116))


def cover_a(c, product):
    W, H = 1536, 2048
    im = gradient(W, H, c['deep'], c['deep2']).convert('RGBA')
    d = ImageDraw.Draw(im)
    for gx in range(0, W, 96):
        d.line((gx, 0, gx, H), fill=(20, 54, 92, 90), width=1)
    for gy in range(0, H, 96):
        d.line((0, gy, W, gy), fill=(20, 54, 92, 90), width=1)
    # top brand
    d.rounded_rectangle((96, 72, 154, 130), radius=16, fill=c['primary'])
    tiles(d, 125, 101, 42, [(255, 255, 255), (185, 222, 250), (140, 190, 235), (255, 255, 255)])
    d.text((178, 76), 'Microsoft for Beginners', font=font(FONT_SE, 36), fill=(229, 241, 252))
    d.text((96, 148), c['kicker'], font=font(FONT_CN, 27), fill=(152, 190, 226))
    d.line((96, 204, W - 96, 204), fill=(36, 76, 120), width=3)
    # hero
    d.rounded_rectangle((96, 268, 620, 326), radius=29, fill=c['primary'])
    d.text((358, 297), '官方公开课 · 零基础也能学', font=font(FONT_CN, 27), fill=(255, 255, 255), anchor='mm')
    d.text((92, 384), c['title1'], font=font(FONT_CN, 108), fill=(255, 255, 255))
    d.text((88, 520), c['title2'], font=font(FONT_CN, 118), fill=c['accent'] if product == 'genai' else c['accent'])
    d.text((96, 690), c['en'], font=font(FONT_SE, 46), fill=(179, 212, 240))
    d.text((96, 770), c['sub'], font=font(FONT_CN, 31), fill=(214, 231, 245))
    # decorative mark
    if product == 'genai':
        spark(d, 1300, 480, 150, c['primary'])
        spark(d, 1300, 480, 70, c['accent'])
    else:
        node_graph(d, 1300, 480, 135, [c['primary'], c['accent'], c['accent2'], c['primary'], c['accent']])
    # wrap draw with image reference for shadow_rect
    d._image = im
    hero_panel(d, c, product)
    d = ImageDraw.Draw(im)
    # stats
    xx = 96
    for big, small in c['stats']:
        d.rounded_rectangle((xx, 1510, xx + 432, 1646), radius=24, fill=(18, 52, 92),
                            outline=(47, 92, 138), width=2)
        d.text((xx + 30, 1534), big, font=font(FONT_CN, 50), fill=(255, 255, 255))
        d.text((xx + 30, 1600), small, font=font(FONT_CN, 25), fill=(166, 201, 233))
        xx += 450
    d.text((96, 1690), c['bottom'], font=font(FONT_CN, 44), fill=(255, 255, 255))
    footer(im, c, dark=True)
    out = os.path.join(ROOT, c['dir'], c['cover_a'])
    im.convert('RGB').save(out, 'PNG', optimize=True)
    print('saved', out)
    return out


def path_panel(d, c, product):
    im = d._image
    y, h = 1010, 500
    for i, (no, title, sub) in enumerate(c['steps']):
        cx = 96 + i * 462
        col = [c['primary'], c['accent'], c['accent2']][i]
        shadow_rect(im, (cx, y, cx + 424, y + h), 28, (255, 255, 255, 250), offset=(0, 8), blur=12)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((cx, y, cx + 424, y + h), radius=28, outline=(218, 228, 240), width=3)
        gradient_round(im, (cx + 28, y + 28, cx + 112, y + 92), 16, col, c['primary_d'])
        d = ImageDraw.Draw(im)
        d.text((cx + 70, y + 60), no, font=font(FONT_SE, 28), fill=(255, 255, 255), anchor='mm')
        d.text((cx + 28, y + 130), title, font=font(FONT_CN, 48), fill=c['deep'])
        d.text((cx + 28, y + 226), sub, font=font(FONT_CN, 25), fill=(91, 105, 129))
        # Fluent tiles illustration
        tiles(d, cx + 212, y + 376, 126, [col, (200, 224, 246), c['primary'], (235, 243, 250)])
        if i < 2:
            d.polygon([(cx + 432, y + 244), (cx + 456, y + 262), (cx + 432, y + 280)], fill=c['primary'])


def cover_b(c, product):
    W, H = 1536, 2048
    im = gradient(W, H, (250, 252, 255), (232, 241, 250)).convert('RGBA')
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 30, H), fill=c['primary'])
    d.rectangle((30, 0, 42, H), fill=c['accent'])
    # top brand
    d.rounded_rectangle((96, 72, 154, 130), radius=16, fill=c['primary'])
    tiles(d, 125, 101, 42, [(255, 255, 255), (185, 222, 250), (140, 190, 235), (255, 255, 255)])
    d.text((178, 76), 'Microsoft for Beginners', font=font(FONT_SE, 36), fill=c['deep'])
    d.text((96, 148), c['kicker'], font=font(FONT_CN, 27), fill=(91, 105, 129))
    d.line((96, 204, W - 96, 204), fill=(213, 226, 240), width=3)
    # hero
    d.text((92, 278), '不用先懂算法', font=font(FONT_CN, 104), fill=c['deep'])
    d.text((88, 424), '跟着官方课学会', font=font(FONT_CN, 104), fill=c['deep'])
    d.text((92, 570), c['title1'], font=font(FONT_CN, 110), fill=c['primary'])
    d.text((96, 726), c['en'], font=font(FONT_SE, 43), fill=(91, 105, 129))
    d.text((96, 800), c['sub'], font=font(FONT_CN, 30), fill=(91, 105, 129))
    d._image = im
    path_panel(d, c, product)
    d = ImageDraw.Draw(im)
    # badges
    xx = 96
    for i, b in enumerate(c['badges']):
        d.rounded_rectangle((xx, 1580, xx + 432, 1670), radius=22, fill=(255, 255, 255),
                            outline=(218, 228, 240), width=2)
        d.text((xx + 30, 1605), b, font=font(FONT_CN, 32), fill=[c['primary'], c['accent'], c['accent2']][i])
        xx += 450
    d.text((96, 1710), '无需编程基础 · 免费开源 · 双端图解', font=font(FONT_CN, 31), fill=(91, 105, 129))
    footer(im, c, dark=False)
    out = os.path.join(ROOT, c['dir'], c['cover_b'])
    im.convert('RGB').save(out, 'PNG', optimize=True)
    print('saved', out)
    return out


def main(product):
    c = CFG[product]
    paths = [icon_a(c, product), icon_b(c, product), cover_a(c, product), cover_b(c, product)]
    outzip = os.path.join(ROOT, c['zip'])
    with zipfile.ZipFile(outzip, 'w', zipfile.ZIP_DEFLATED) as z:
        for p in paths:
            z.write(p, os.path.basename(p))
    print('zip:', outzip, os.path.getsize(outzip), 'bytes')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'genai')
