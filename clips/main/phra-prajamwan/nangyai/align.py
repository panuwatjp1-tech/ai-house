import json,glob,re,difflib,urllib.request
d=json.load(open(glob.glob('/tmp/claude-tool-results/*/toolu_0193Uef1FfmFqgeASTx8Dmqy*')[0])); t=d['transcripts'][0]; print(t['text']); print(t['words_truncated'],t['word_count'],len(t['words']))
W=t['words']
if t['words_truncated']:
    W=json.load(urllib.request.urlopen(t['words_download_url'])); W=W['words'] if isinstance(W,dict) else W
cl=lambda s:re.sub(r'[^\u0e00-\u0e7f]|ๆ','',s)
A=[];T=[]
for w in W:
    c=cl(w['text']); n=len(c)
    for i,ch in enumerate(c): A.append(ch); T.append(w['start']+(w['end']-w['start'])*i/n)
end=max(w['end'] for w in W); L=[l.strip() for l in open('script.txt')]; B=[];own=[]
for i,l in enumerate(L):
    for ch in cl(l): B.append(ch); own.append(i)
sm=difflib.SequenceMatcher(None,A,B,False); st={}
for a,b,n in sm.get_matching_blocks():
    for k in range(n): st.setdefault(own[b+k],T[a+k])
print('ratio',sm.ratio()); S=[st.get(i) for i in range(len(L))]
json.dump([S,L,end],open('cap.json','w'),ensure_ascii=False)
for i,(s,l) in enumerate(zip(S,L)): print(i,None if s is None else round(s,2),l)
print(end)
