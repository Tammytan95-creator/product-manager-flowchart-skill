#!/usr/bin/env python3
"""校验公开技能包的结构、引用和示例图册。"""
from pathlib import Path
from urllib.parse import unquote
from xml.etree import ElementTree as E
import re
import hashlib
import json

root=Path(__file__).resolve().parents[1]
skill=root/'skills/business-swimlane-diagram/SKILL.md'
text=skill.read_text(encoding='utf-8')
assert text.startswith('---\n'), '技能缺少元数据'
front=text.split('---',2)[1]
assert re.search(r'^name: business-swimlane-diagram$',front,re.M), '技能名称不匹配'
assert re.search(r'^description: .+',front,re.M), '缺少技能说明'
errors=[]
for p in root.rglob('*.md'):
 if '.git' in p.parts:continue
 for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
  if re.match(r'[a-zA-Z][a-zA-Z0-9+.-]*:',target) or target.startswith('#'):continue
  target=unquote(target.split('#')[0])
  if target and not (p.parent/target).resolve().exists():errors.append(f'{p.relative_to(root)}: 引用不存在：{target}')
 for marker in ['/Users/','/var/folders/','/private/tmp/']:
  if marker in p.read_text(encoding='utf-8'):errors.append(f'{p.relative_to(root)}: 含本机路径')
assert not errors, '\n'.join(errors)
atlas=E.parse(root/'examples/diet-photo/workflow-atlas.drawio').getroot()
pages={d.get('id') for d in atlas.findall('diagram')}
assert pages=={'main','clarify','revise','sending'}, '案例图册页面不完整'
for c in atlas.iter('mxCell'):
 assert 'shape=process' not in c.get('style',''), '仍存在带双侧竖线的过程框'
for obj in atlas.iter('object'):
 link=obj.get('link','')
 if link.startswith('data:page/'):assert link.removeprefix('data:page/') in pages, '页间链接不存在'
manifest=json.loads((root/'skills/business-swimlane-diagram/third_party/manufacturing-flowchart-skill/provenance.json').read_text(encoding='utf-8'))
for item in manifest['copied_files']:
 data=(root/item['local_path']).read_bytes()
 actual=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
 assert actual==item['upstream_git_blob_sha1'], f"第三方文件与记录的原始版本不符：{item['local_path']}"
print('技能结构、相对引用、图册页面、单层框和第三方原文件校验通过。')
