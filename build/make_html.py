"""Inject data/te-kb.json into build/template.html -> dist/TE_Agent.html"""
import os
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
K = open(os.path.join(R, 'data', 'te-kb.json'), encoding='utf-8').read().replace('</', '<\\/')
t = open(os.path.join(R, 'build', 'template.html'), encoding='utf-8').read().replace('__DATA__', K)
open(os.path.join(R, 'dist', 'TE_Agent.html'), 'w', encoding='utf-8').write(t)
print(os.path.getsize(os.path.join(R, 'dist', 'TE_Agent.html')) // 1024, 'KB')
