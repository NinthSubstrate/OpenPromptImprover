import json,random,re,sys,time,urllib.request,concurrent.futures as cf,os
URL='http://127.0.0.1:8791/v1/chat/completions'
if sys.argv[1]=='items':
    r=random.Random(2026); g=[json.loads(l) for l in open('data/gsm8k_test.jsonl')]; f=[json.loads(l) for l in open('data/ifeval.jsonl')]
    out=[{'id':f'gsm{i}','set':'gsm8k','raw':g[i]['question']+'\n\nEnd your reply with a line in this form: Answer: <number>','gold':g[i]['answer'].split('####')[1].strip().replace(',','')} for i in sorted(r.sample(range(len(g)),30))]
    out+=[{'id':f"if{f[i]['key']}",'set':'ifeval','raw':f[i]['prompt'],'ins':f[i]['instruction_id_list'],'kw':f[i]['kwargs']} for i in sorted(r.sample(range(len(f)),30))]
    json.dump(out,open('items.json','w')); print(len(out)); sys.exit()
def ask(p):
    b=json.dumps({'messages':[{'role':'user','content':p}],'temperature':0,'seed':1,'max_tokens':1000,'chat_template_kwargs':{'enable_thinking':False}}).encode()
    d=json.load(urllib.request.urlopen(urllib.request.Request(URL,b,{'content-type':'application/json'}),timeout=900)); c=d['choices'][0]
    return {'text':c['message'].get('content') or '','think':len(c['message'].get('reasoning_content') or ''),'finish':c['finish_reason'],'tokens':d['usage']['completion_tokens']}
P=json.load(open('prompts.json')); done=set()
if os.path.exists('replies.jsonl'): done={(json.loads(l)['id'],json.loads(l)['cond']) for l in open('replies.jsonl')}
# one item at a time, so an early stop still leaves complete pairs
g=[p for p in P if p['set']=='gsm8k']; f=[p for p in P if p['set']=='ifeval']; gate=[p for p in P if p['set']=='gate']
jobs=[(p['id'],c,t) for pair in zip(g,f) for p in pair for c,t in p['prompts'].items()]+[(p['id'],c,t) for p in gate for c,t in p['prompts'].items()]
jobs=[j for j in jobs if (j[0],j[1]) not in done]; 
if len(sys.argv)>2: jobs=jobs[:int(sys.argv[2])]
t0=time.time(); n=0; tok=0
with open('replies.jsonl','a') as out, cf.ThreadPoolExecutor(12) as ex:
    futs={ex.submit(ask,t):(i,c) for i,c,t in jobs}
    for fu in cf.as_completed(futs):
        i,c=futs[fu]; r=fu.result(); out.write(json.dumps({'id':i,'cond':c,**r})+'\n'); out.flush(); n+=1; tok+=r['tokens']
        if n%25==0 or n==len(jobs): print(n,'of',len(jobs),round(time.time()-t0),'s',round(tok/(time.time()-t0),1),'tok/s',flush=True)
