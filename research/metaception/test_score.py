import score as s
assert s.gsm('so 12 left.\nAnswer: 1,240','1240') and s.gsm('**Answer:** $64','64') and s.gsm('Answer: 3.0','3') and s.gsm('it is 7.','7')
assert not s.gsm('Answer: 63','64') and not s.gsm('no idea','4') and not s.gsm('Answer: 4\nWait. Answer: 5','4')
assert s.answer_part('## Plan\nx, y\n## Answer\nhello')=='hello' and s.answer_part('plain')=='plain' and s.answer_part('a\n## Answer\n')=='a\n## Answer\n'
it={'ins':['punctuation:no_comma'],'kw':[{}],'raw':'Write one line without commas.','set':'ifeval'}
assert s.ife('no commas here',it) and not s.ife('one, two',it)
assert s.right(s.answer_part('My plan, in steps\n## Answer\nno commas'),it) and not s.right('My plan, in steps\n## Answer\nno commas',it)
assert s.mcnemar(0,0)==1 and abs(s.mcnemar(0,5)-0.0625)<1e-9 and abs(s.mcnemar(1,9)-0.021484375)<1e-9
ids=list(range(30)); S={(i,'a'):1 for i in ids}|{(i,'b'):int(i>5) for i in ids}; r=s.compare('a','b',ids,S)
assert r['diff']==20 and r['only_first']==6 and r['only_second']==0 and r['p']==0.031, r
bad=[]
for k,i in s.items.items():
    if i['set']=='ifeval':
        try: s.ife('A short reply.',i)
        except Exception as e: bad.append((k,repr(e)))
assert not bad, bad
print('scorer tests pass;',len(s.items),'items load')
