import json,time,urllib.request,concurrent.futures as cf,os
URL='http://127.0.0.1:8791/v1/chat/completions'; LIMIT=4096
def loops(t):
    for L in range(20,601):
        k=max(6,-(-400//L))
        if len(t)>=L*k and t[-L*k:]==t[-L:]*k and t[-L:].strip(): return True
    return False
def ask(p):
    b=json.dumps({'messages':[{'role':'user','content':p}],'temperature':0,'seed':1,'max_tokens':LIMIT,'stream':True,'chat_template_kwargs':{'enable_thinking':False}}).encode()
    t='';n=0;fin=None
    with urllib.request.urlopen(urllib.request.Request(URL,b,{'content-type':'application/json'}),timeout=600) as r:
        for l in r:
            if not l.startswith(b'data: ') or l.strip()==b'data: [DONE]': continue
            d=json.loads(l[6:]); c=(d.get('choices') or [None])[0]
            if not c: continue
            x=c['delta'].get('content')
            if x: t+=x; n+=1
            fin=c.get('finish_reason') or fin
            if x and n%64==0 and loops(t): fin='loop'; break
    return {'text':t,'think':0,'finish':fin,'tokens':n}
if __name__=='__main__':
    jobs=[]
    for a,b,o in [('replies.jsonl','prompts.json','long1.jsonl'),('replies2.jsonl','prompts2.json','long2.jsonl')]:
        P={p['id']:p for p in json.load(open(b))}; done={(json.loads(l)['id'],json.loads(l)['cond']) for l in open(o)} if os.path.exists(o) else set()
        jobs+=[(r['id'],r['cond'],P[r['id']]['prompts'][r['cond']],o) for r in map(json.loads,open(a)) if r['finish']!='stop' and (r['id'],r['cond']) not in done]
    t0=time.time(); tok=n=0; print(len(jobs),'to redo',flush=True)
    with cf.ThreadPoolExecutor(10) as ex:
        fu={ex.submit(ask,j[2]):j for j in jobs}
        for f in cf.as_completed(fu):
            i,c,_,o=fu[f]; r=f.result(); open(o,'a').write(json.dumps({'id':i,'cond':c,**r})+'\n'); n+=1; tok+=r['tokens']
            print(n,'of',len(jobs),round(time.time()-t0),'s',round(tok/(time.time()-t0),1),'tok/s',flush=True)
