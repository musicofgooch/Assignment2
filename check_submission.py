#!/usr/bin/env python3
"""Checks packaging and answer types; it does not reveal or check answers."""
from pathlib import Path
import json, sys
p=Path(sys.argv[1] if len(sys.argv)>1 else '.')
errors=[]
def check(ok,msg):
    if not ok: errors.append(msg)
def integer(x): return type(x) is int
try:
    a=json.loads((p/'answers.json').read_text())
    for m in ['first_fit','best_fit','worst_fit']:
        rows=a['memory'][m];check(len(rows)==4,m+': need four request rows')
        for r in rows:
            check(integer(r['block']) and 1<=r['block']<=9,m+': block must be 1..9')
            check(len(r['remaining'])==9 and all(integer(v) and v>=0 for v in r['remaining']),m+': need nine remaining capacities')
    b=a['banker'];check(type(b['safe']) is bool,'banker.safe must be true or false')
    for k,n in [('need',5),('work_after',5)]:
        check(len(b[k])==n and all(len(r)==3 and all(integer(v) and v>=0 for v in r) for r in b[k]),'banker.'+k+': need a 5x3 integer matrix')
    check(sorted(b['safe_sequence'])==['P1','P2','P3','P4','P5'],'safe_sequence: use each process once')
    req=b['request_p2'];check(type(req['grant']) is bool,'request grant must be boolean')
    check(type(req['reasons']) is list and len(req['reasons'])==len(set(req['reasons'])) and all(r in ['exceeds_need','insufficient_available','unsafe_after_tentative_allocation','safe_to_grant'] for r in req['reasons']),'request reasons: use distinct codes from the instructions')
    for m in ['fifo','lru','optimal']:
        check(all(integer(a['page_faults'][m][str(n)]) and 0<=a['page_faults'][m][str(n)]<=20 for n in [3,4,5,7]),m+': fill all four fault counts')
    check(all(integer(a['belady'][k]) for k in ['frames_3','frames_4']) and type(a['belady']['anomaly']) is bool,'Fill Belady counts and boolean')
except Exception as e: errors.append('answers.json could not be checked: '+str(e))
for name in ['fifo','tcpServer','tcpClient']:
    check(sum((p/(name+ext)).is_file() for ext in ['.c','.cpp'])==1,'Include exactly one '+name+'.c or '+name+'.cpp')
check((p/'report.pdf').is_file() or (p/'report.docx').is_file(),'Include report.pdf or report.docx')
if errors:
    print('\n'.join('- '+x for x in errors));sys.exit(1)
print('Packaging and answer types passed. This does not check correctness. ZIP the files at the top level and submit to Gradescope.')
