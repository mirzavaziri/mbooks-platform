# shared by chN.py: reads a chapter, compares its numeric answers with the recomputed ones, checks labels and dashes
import re,os
def chapter(f): return open(os.path.dirname(os.path.abspath(__file__))+'/../src/'+f).read()
def compare(s,ANS):
    got=dict(re.findall(r'::: تمرین #([a-z0-9-]+)[^\n]*\n(?:(?!:::\n).*\n)*?--- جواب عددی: (\d+)',s))
    assert set(got)==set(ANS),(set(got)^set(ANS))
    for k,v in ANS.items(): assert int(got[k])==v,(k,got[k],v)
    assert '—' not in re.sub(r'^- \*\*.*$|<!--.*?-->','',s,flags=re.M|re.S)
def has(s,*xs):
    for x in xs: assert str(x) in s,x
