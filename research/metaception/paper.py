"""Builds paper.html from the text below, results.json, prompts.json and the arXiv records."""
import json,re,html,os,sys
X={}
for f in ['rel.xml','rel2.xml','mp.xml']:
    for e in re.findall(r'<entry>(.*?)</entry>',open(f,encoding='utf8').read(),re.S):
        g=lambda t:html.unescape(re.sub(r'\s+',' ',re.search(rf'<{t}[^>]*>(.*?)</{t}>',e,re.S).group(1)).strip())
        i=g('id').split('/')[-1].split('v')[0]; X[i]={'t':g('title'),'y':g('published')[:4],'a':[html.unescape(a) for a in re.findall(r'<name>(.*?)</name>',e)]}
used=[]
def cite(m):
    ids=m.group(1).split(',')
    for i in ids:
        if i not in used: used.append(i)
    return '['+', '.join(f'<a href="#r{used.index(i)+1}">{used.index(i)+1}</a>' for i in ids)+']'
def refs():
    out=[]
    for n,i in enumerate(used,1):
        r=X[i]; a=r['a']; who=', '.join(a) if len(a)<=6 else ', '.join(a[:6])+' et al.'
        out.append(f'<li id="r{n}">{html.escape(who).rstrip(".")}. <i>{html.escape(r["t"])}</i>. arXiv:<a href="https://arxiv.org/abs/{i}">{i}</a>, {r["y"]}.</li>')
    return '<ol class="refs">'+''.join(out)+'</ol>'
P=json.load(open('prompts.json')); ex=next(p for p in P if p['set']=='gsm8k'); full=ex['prompts']['metaception'].split('## Read this last\n')[1]
pre=lambda t:'<pre>'+html.escape(t)+'</pre>'
part=lambda n:open(f'text/{n}.html',encoding='utf8').read()
body=''.join(part(n) for n in ['1-intro','2-related','3-method','4-experiment','5-results','6-discussion'])
import tables
body=body.replace('{{METHOD}}',pre(full)).replace('{{T1}}',tables.t1()).replace('{{T2}}',tables.t2()).replace('{{T3}}',tables.t3()); abstract=part('0-abstract')
body=re.sub(r'\{\{cite:([\d.,]+)\}\}',cite,body)
app=part('7-appendix').replace('{{EXAMPLE}}',pre(ex['prompts']['metaception'])).replace('{{PROTOCOL}}',pre(open('PROTOCOL.md').read())).replace('{{LIMIT}}',pre(open('longer/LIMIT.md').read()))
css='''@page{size:A4;margin:22mm 20mm}*{box-sizing:border-box}body{font:11.5pt/1.5 Georgia,"Times New Roman",serif;color:#111;background:#fff;overflow-wrap:anywhere;max-width:44rem;margin:2rem auto;padding:0 1.2rem}h1{font-size:1.75rem;line-height:1.2;text-align:center;margin:0 0 .6rem}.by{text-align:center;margin:0 0 1.6rem}.abs{margin:0 1.5rem 1.6rem;font-size:.95em}.abs b{display:block;text-align:center}h2{font-size:1.18rem;margin:1.7rem 0 .5rem}h3{font-size:1rem;margin:1.1rem 0 .3rem}p{margin:0 0 .75rem}pre{font:13px/1.45 ui-monospace,"DejaVu Sans Mono",monospace;white-space:pre-wrap;overflow-wrap:anywhere;background:#f5f5f2;border:1px solid #ddd;padding:.7rem .9rem}table{border-collapse:collapse;width:100%;margin:.4rem 0 .4rem;font-size:.92em;font-variant-numeric:tabular-nums}th,td{overflow-wrap:normal;padding:.3rem .5rem;text-align:right;border-bottom:1px solid #ccc}th:first-child,td:first-child{text-align:left}thead th{border-bottom:1.5px solid #111}caption{text-align:left;font-size:.95em;margin-bottom:.3rem}.t{overflow-x:auto;margin:1rem 0;break-inside:avoid}.refs{font-size:.9em;padding-left:1.6rem}.refs li{margin:.25rem 0}a{color:#1a3e8c}@media print{pre{font-size:8.5pt}body{margin:0;max-width:none;padding:0}h2,h3{break-after:avoid}a{color:inherit;text-decoration:none}}'''
doc=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="author" content="Ninth Substrate"><title>METACEPTION: telling a language model that its prompt was improved automatically</title><meta name="claude:search" content="An academic paper in plain black on white: a pilot study of METACEPTION, a closing note that tells a language model its prompt was improved automatically. Covers related work, the full prompt, methods, three result tables, a rerun with longer replies, limits and references. People read it from top to bottom."><style>{css}</style></head><body>
<h1>METACEPTION: Telling a Language Model That Its Prompt Was Improved Automatically</h1><p class="by">Ninth Substrate<br>25 December 2026. Pilot study, not peer reviewed.</p><div class="abs"><b>Abstract</b>{abstract}</div>{body}<h2>References</h2>{refs()}{app}</body></html>'''
left=re.findall(r'\{\{[^}]*\}\}|TODO',doc)
open('paper.html','w',encoding='utf8').write(doc); print('built;',len(used),'references; unfilled:',left)
