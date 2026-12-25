"""Scores replies.jsonl as set out in PROTOCOL.md. Usage: score.py REPLIES OUT"""
import json,re,sys,random,math,collections
sys.path.insert(0,'ifeval')
import evaluation_lib as ev, langdetect
langdetect.DetectorFactory.seed=0
CONDS=['raw','improved','rar','noframe','metaception']
items={i['id']:i for i in json.load(open('items.json'))}
def answer_part(t):
    h=list(re.finditer(r'^#{1,6}\s*\**Answer\**:?\**\s*$',t,re.M|re.I))
    rest=t[h[-1].end():].strip() if h else ''
    return rest or t
num=r'-?\$?\s*-?[\d,]*\.?\d+'
def gsm(t,gold):
    m=re.findall(r'Answer\W{0,6}('+num+')',t,re.I) or re.findall(num,t)
    if not m: return False
    try: return abs(float(re.sub(r'[$,\s]','',m[-1]))-float(gold))<1e-6
    except ValueError: return False
def ife(t,it):
    inp=ev.InputExample(key=0,instruction_id_list=it['ins'],prompt=it['raw'],kwargs=[{k:v for k,v in d.items() if v is not None} for d in it['kw']])
    return bool(ev.test_instruction_following_strict(inp,{it['raw']:t}).follow_all_instructions)
def right(t,it): return gsm(t,it['gold']) if it['set']=='gsm8k' else ife(t,it)
def mcnemar(b,c):
    n=b+c
    return 1.0 if n==0 else min(1.0,2*sum(math.comb(n,k) for k in range(min(b,c)+1))/2**n)
def compare(a,b,ids,S):
    x=[S[i,a] for i in ids]; y=[S[i,b] for i in ids]; d=[p-q for p,q in zip(x,y)]
    r=random.Random(2026); bs=sorted(100*sum(r.choices(d,k=len(d)))/len(d) for _ in range(10000))
    win=sum(p>q for p,q in zip(x,y)); lose=sum(p<q for p,q in zip(x,y))
    return {'diff':round(100*sum(d)/len(d),1),'ci':[round(bs[249],1),round(bs[9749],1)],'only_first':win,'only_second':lose,'p':round(mcnemar(win,lose),3)}
if __name__=='__main__':
    R={(r['id'],r['cond']):r for r in map(json.loads,open(sys.argv[1]))}
    out={}
    for part in ['main','whole']:
        S={(i,c):int(right(answer_part(R[i,c]['text']) if part=='main' else R[i,c]['text'],items[i])) for (i,c) in R if i in items}
        for s in ['gsm8k','ifeval']:
            ids=[i for i,v in items.items() if v['set']==s and all((i,c) in R for c in CONDS)]
            out[f'{s} {part}']={'n':len(ids),'correct':{c:sum(S[i,c] for i in ids) for c in CONDS},'compare':{b:compare('metaception',b,ids,S) for b in ['improved','rar','noframe']}}
            if part=='main': out[f'{s} length']={c:{'mean tokens':round(sum(R[i,c]['tokens'] for i in ids)/max(1,len(ids))),'cut off':sum(R[i,c]['finish']!='stop' for i in ids),'answer heading':sum(answer_part(R[i,c]['text'])!=R[i,c]['text'] for i in ids)} for c in CONDS}
    json.dump(out,open(sys.argv[2],'w'),indent=1); print(json.dumps(out,indent=1))
