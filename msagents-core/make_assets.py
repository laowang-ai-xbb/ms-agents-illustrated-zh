# -*- coding: utf-8 -*-
"""兼容入口：调用共享的微软 Fluent 图标/封面生成器（agents）。"""
import os, runpy, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.argv = [sys.argv[0], 'agents']
runpy.run_path(os.path.join(ROOT, 'make_microsoft_assets.py'), run_name='__main__')
