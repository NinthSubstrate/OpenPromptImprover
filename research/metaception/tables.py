import json
r=json.load(open('results.json')); N={'raw':'Raw','improved':'Improved','rar':'RaR','noframe':'No framing','metaception':'METACEPTION'}
def t1():
    h='<div class="t"><table><caption><b>Table 1.</b> Items correct out of 30 (main score), mean reply length in tokens, and replies cut off at 1,000 tokens.</caption><thead><tr><th>Condition</th><th>GSM8K</th><th>IFEval</th><th>GSM8K length</th><th>IFEval length</th><th>Cut off, both sets</th></tr></thead><tbody>'
    for c,n in N.items():
        g,i=r['gsm8k length'][c],r['ifeval length'][c]
        h+=f"<tr><td>{n}</td><td>{r['gsm8k main']['correct'][c]}</td><td>{r['ifeval main']['correct'][c]}</td><td>{g['mean tokens']}</td><td>{i['mean tokens']}</td><td>{g['cut off']+i['cut off']}</td></tr>"
    return h+'</tbody></table></div>'
sg=lambda x:('+' if x>0 else '−' if x<0 else '')+f'{abs(x):.1f}'
def t2():
    h='<div class="t"><table><caption><b>Table 2.</b> METACEPTION against each other condition (main score). Differences are in percentage points. "Only" counts items that one condition got right and the other got wrong.</caption><thead><tr><th>Set and comparison</th><th>Difference</th><th>95% interval</th><th>Only METACEPTION</th><th>Only the other</th><th>p</th></tr></thead><tbody>'
    for s,n in [('gsm8k','GSM8K'),('ifeval','IFEval')]:
        for b,c in r[s+' main']['compare'].items(): h+=f"<tr><td>{n}, against {N[b]}</td><td>{sg(c['diff'])}</td><td>{sg(c['ci'][0])} to {sg(c['ci'][1])}</td><td>{c['only_first']}</td><td>{c['only_second']}</td><td>{c['p']:.3f}</td></tr>"
    return h+'</tbody></table></div>'

L=json.load(open('longer/results3.json'))
def t3():
    h='<div class="t"><table><caption><b>Table 3.</b> Items correct out of 30 with each reply limit (main score), and replies that did not finish, both sets together.</caption><thead><tr><th>Condition</th><th>GSM8K, 1,000</th><th>GSM8K, 4,096</th><th>IFEval, 1,000</th><th>IFEval, 4,096</th><th>Unfinished, 1,000</th><th>Unfinished, 4,096</th></tr></thead><tbody>'
    for c,n in N.items():
        g,i=L['gsm8k'],L['ifeval']
        h+=f"<tr><td>{n}</td><td>{g['before'][c]}</td><td>{g['correct'][c]}</td><td>{i['before'][c]}</td><td>{i['correct'][c]}</td><td>{r['gsm8k length'][c]['cut off']+r['ifeval length'][c]['cut off']}</td><td>{g['unfinished'][c]+i['unfinished'][c]}</td></tr>"
    return h+'</tbody></table></div>'
