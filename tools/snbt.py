# Small reader for the SNBT files of FTB Quests, used by gen_quests.py.
import re,json,glob,os
def parse(s):
    i=0;n=len(s)
    def ws():
        nonlocal i
        while i<n and (s[i] in ' \t\r\n,'): i+=1
    def val():
        nonlocal i
        ws(); c=s[i]
        if c=='{':
            i+=1; d={}
            while True:
                ws()
                if s[i]=='}': i+=1; return d
                if s[i]=='"': k=st()
                else:
                    m=re.compile(r'[^:\s]+').match(s,i); k=m.group(0); i=m.end()
                ws(); assert s[i]==':',s[i-30:i+30]; i+=1; d[k]=val()
        if c=='[':
            i+=1; l=[]
            m=re.compile(r'[BIL];').match(s,i)
            if m: i=m.end()
            while True:
                ws()
                if s[i]==']': i+=1; return l
                l.append(val())
        if c=='"': return st()
        m=re.compile(r'[^,\s\]\}]+').match(s,i); i=m.end(); t=m.group(0)
        if t in('true','false'): return t=='true'
        u=re.sub(r'[bdfsL]$','',t)
        try: return float(u) if '.' in u else int(u)
        except ValueError: return t
    def st():
        nonlocal i
        i+=1; o=[]
        while s[i]!='"':
            if s[i]=='\\': o.append({'n':'\n'}.get(s[i+1],s[i+1])); i+=2
            else: o.append(s[i]); i+=1
        i+=1; return ''.join(o)
    return val()
def load(p): return parse(open(p,encoding='utf-8').read())
