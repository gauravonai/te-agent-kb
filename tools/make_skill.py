"""Package skill/te-agent + data/te-kb.json + build scripts into dist/te-agent.skill (zip)."""
import os, zipfile
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
out = os.path.join(R, 'dist', 'te-agent.skill')
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for base, _, files in os.walk(os.path.join(R, 'skill', 'te-agent')):
        for f in files:
            if '__pycache__' in base: continue
            p = os.path.join(base, f); z.write(p, os.path.relpath(p, os.path.join(R, 'skill')))
    z.write(os.path.join(R, 'data', 'te-kb.json'), 'te-agent/data/te-kb.json')
    for f in ('build_kb.py', 'hdscs_src.py', 'make_html.py', 'template.html'):
        z.write(os.path.join(R, 'build', f), 'te-agent/scripts/' + f)
print(out, os.path.getsize(out) // 1024, 'KB')
