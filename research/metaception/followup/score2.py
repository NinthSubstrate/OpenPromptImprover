"""Scores the follow-up as set out in FOLLOWUP.md: whole reply, new against old."""
import json, score as s
items={i['id']:i for i in json.load(open('items2.json'))}; R={(r['id'],r['cond']):r for r in map(json.loads,open('replies2.jsonl'))}; ids=list(items); C=['raw','old','new']
S={(i,c):int(s.ife(R[i,c]['text'],items[i])) for i in ids for c in C}
def share(c):
    a=b=0
    for i in ids:
        for k,kw in zip(items[i]['ins'],items[i]['kw']): a+=s.ife(R[i,c]['text'],{**items[i],'ins':[k],'kw':[kw]}); b+=1
    return f'{a} of {b}'
out={'n':len(ids),'every instruction followed':{c:sum(S[i,c] for i in ids) for c in C},'single instructions followed (not planned)':{c:share(c) for c in C},'mean tokens':{c:round(sum(R[i,c]['tokens'] for i in ids)/len(ids)) for c in C},'cut off':{c:sum(R[i,c]['finish']!='stop' for i in ids) for c in C},'new against old (planned)':s.compare('new','old',ids,S),'new against raw':s.compare('new','raw',ids,S),'old against raw':s.compare('old','raw',ids,S)}
json.dump(out,open('results2.json','w'),indent=1); print(json.dumps(out,indent=1))
