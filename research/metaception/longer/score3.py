"""Scores the larger-limit rerun as set out in LIMIT.md. Replies that ended on their own are kept from the first run."""
import json, score as s
def load(old,new):
    R={(r['id'],r['cond']):r for r in map(json.loads,open(old))}; N={(r['id'],r['cond']):r for r in map(json.loads,open(new))}
    need={k for k,r in R.items() if r['finish']!='stop'}; assert set(N)==need,(len(N),len(need))
    same=sum(R[k]['text'][:300]==N[k]['text'][:300] for k in need)
    return R,{**R,**N},need,same
if __name__=='__main__':
    out={}
    R0,R,need,same=load('replies.jsonl','long1.jsonl'); C=s.CONDS; tot={}
    S={(i,c):int(s.right(s.answer_part(R[i,c]['text']),s.items[i])) for i in s.items for c in C}
    S0={(i,c):int(s.right(s.answer_part(R0[i,c]['text']),s.items[i])) for i in s.items for c in C}
    W={(i,c):int(s.right(R[i,c]['text'],s.items[i])) for i in s.items for c in C}
    out['redone']={'replies':len(need),'same first 300 characters':same,'now finished':sum(R[k]['finish']=='stop' for k in need),'stopped for repeating':sum(R[k]['finish']=='loop' for k in need),'still cut off':sum(R[k]['finish']=='length' for k in need)}
    for n in ['gsm8k','ifeval']:
        ids=[i for i,v in s.items.items() if v['set']==n]
        out[n]={'correct':{c:sum(S[i,c] for i in ids) for c in C},'before':{c:sum(S0[i,c] for i in ids) for c in C},'whole reply':{c:sum(W[i,c] for i in ids) for c in C},'mean tokens':{c:round(sum(R[i,c]['tokens'] for i in ids)/len(ids)) for c in C},'unfinished':{c:sum(R[i,c]['finish']!='stop' for i in ids) for c in C},'metaception against':{b:s.compare('metaception',b,ids,S) for b in ['improved','rar','noframe']}}
    out['both sets, metaception against improved (not planned)']=s.compare('metaception','improved',list(s.items),S)
    R0,R,need,same=load('replies2.jsonl','long2.jsonl'); it={i['id']:i for i in json.load(open('items2.json'))}; ids=list(it); D=['raw','old','new']
    S={(i,c):int(s.ife(R[i,c]['text'],it[i])) for i in ids for c in D}
    out['follow-up']={'redone':len(need),'correct':{c:sum(S[i,c] for i in ids) for c in D},'unfinished':{c:sum(R[i,c]['finish']!='stop' for i in ids) for c in D},'new against old':s.compare('new','old',ids,S),'new against raw':s.compare('new','raw',ids,S)}
    json.dump(out,open('results3.json','w'),indent=1); print(json.dumps(out,indent=1))
