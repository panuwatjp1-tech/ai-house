import json,re,subprocess,sys,os
src=open('build.py').read();ns={};exec(src[:src.index('# line:')],ns)
i=src.index('def txt(');exec(src[i:src.index('ov=[];T=[0]')],ns);txt=ns['txt']
S=1.02;VO=sys.argv[1]
R=(205,20,60,240);YL=(255,214,74,240);OR=(235,120,20,240);DK=(60,20,0,255);Y=(255,214,74,255);WH=(255,255,255,255)
L=[
(['สาววันเสาร์คะ','ทุกตอนที่ผ่านมา','คุณคือผู้ร้าย'],[(121,1.6,1)]),
(['แต่เคยมีใครถามคุณไหม','ว่าเรื่องจริงเป็นยังไง'],[(121,6,1)]),
(['ในป่าใหญ่','คุณคืองูที่ใครๆ ก็กลัว'],[(53,5.4,1)]),
(['แต่ไม่มีใครรู้','ว่างูตัวนั้นแค่หิว'],[(122,1.6,1)]),
(['คุณไล่ตามกบ'],[(52,2.2,1)]),
(['เพราะอยากมีชีวิตรอดเหมือนกัน'],[(122,6,1)]),
(['แต่นางไม้มองเห็นแค่น้ำตาของกบ'],[(55,1,1)]),
(['ไม่มีใครมองเห็นความหิวของคุณ'],[(114,4.6,1)]),
(['นางไม้ที่ไล่คุณไป','คือพระศุกร์'],[(113,4,1)]),
(['วันเสาร์กับวันศุกร์','จึงเป็นคู่ศัตรู'],[(115,4,1)]),
(['อีกชาติหนึ่ง','คุณเกิดเป็นพ่อค้า'],[(124,0,1)]),
(['มีเพื่อนรักเป็นเศรษฐี'],[(86,5.6,1)]),
(['เพื่อนถูกเบี้ยวหนี้'],[(36,.2,1)]),
(['ทุกคนรู้','แต่ไม่มีใครกล้าพูด'],[(85,3.6,1)]),
(['มีแต่คุณ','ที่เดินฝ่าฝนไปบอกความจริง'],[(124,2.6,.5),(124,7,.5)]),
(['คนอื่นว่าคุณปากมาก'],[(63,0,1)]),
(['แต่สำหรับเพื่อน','คุณคือคนเดียวที่จริงใจ'],[(86,1.4,1)]),
(['เพื่อนคนนั้น','คือพระราหู'],[(67,5.6,1)]),
(['วันเสาร์กับวันพุธกลางคืน','จึงเป็นคู่มิตร'],[(87,1,1)]),
(['ยุคนี้ก็ยังเหมือนเดิม','วันเสาร์หน้านิ่ง พูดตรง'],[(126,.6,.45),(126,3,.55)]),
(['ไม่อวยใคร','คนเลยคิดว่าดุ'],[(126,3.8,1)]),
(['แต่พอเพื่อนเดือดร้อน'],[(90,.2,1)]),
(['คนแรกที่มาถึง','คือคุณ'],[(90,2.8,1)]),
(['จำไว้สามข้อ','หนึ่ง พูดตรงได้','แต่เติมน้ำตาลหน่อย'],[(126,5,1)]),
(['สอง เหนื่อยก็บอก','ไม่ต้องแบกคนเดียว'],[(127,1,1)]),
(['สาม ใครเข้าใจผิด','ไม่ต้องรีบแก้ตัว'],[(117,3,1)]),
(['การกระทำจะพูดแทนคุณ'],[(127,6,1)]),
(['จบครบทั้งแปดตอนแล้วนะคะ'],[(128,.4,1)]),
(['ไม่มีใครเป็นผู้ร้ายในทุกเรื่อง'],[(123,6.4,1)]),
(['และไม่มีใครเป็นพระเอกในทุกเรื่องเหมือนกัน'],[(68,6,.5),(59,4,.5)]),
(['คุณเกิดวันไหน','แล้วคู่ศัตรูของคุณ'],[(128,3,1)]),
(['กลายเป็นเพื่อนสนิทไปแล้วหรือยัง','คอมเมนต์มาเลย'],[(128,6,1)]),
]
w=[x for x in json.load(open('a/satw.json')) if x['text'].strip() and not re.search(r'[\[\]a-z]',x['text'])]
ch=[(c,x['start']/S,x['end']/S) for x in w for c in x['text'] if c not in ' !']
full=''.join(c[0] for c in ch);pos=0;PS=[]
for ph,_ in L:
    r=[]
    for p in ph:
        q=p.replace(' ','');k=full.index(q,pos);r.append(ch[k][1]);pos=k+len(q)
    PS.append(r)
E=ch[-1][2]+1.1;PS[0][0]=0
T=[0]+[r[0]-.06 for r in PS[1:]]+[E]
ov=[]
def add(a,b,*r,**k):
    im,y=txt(*r,**k);bb=im.getbbox();p=f'o/sat{len(ov)}.png';im.crop(bb).save(p);ov.append((p,bb[0],y+bb[1],a,b))
def two(a,b,t1,t2,c): add(a,b,t1,118,Y,300);add(a,b,t2,70,WH,430,pill=c)
G=(15,125,70,240);V=(95,40,165,240);O=(225,105,10,240);B=(20,120,200,240)
TM=[(p,PS[i][j] if i or j else 0) for i,(ph,_) in enumerate(L) for j,p in enumerate(ph)]
def at(p): return next(t for q,t in TM if q==p)
def hook(sub,title,end,c): add(0,at(end),title,140,Y,330,stroke=12);add(0,at(end),sub,62,WH,478,pill=c)
def big(a,b,t,s=130): add(at(a),at(b),t,s,Y,300)
def tip(a,b,t): add(at(a),at(b),t,78,DK,320,pill=YL)
hook('ผู้ร้าย หรือ คนที่ไม่มีใครถาม?','สาววันเสาร์','ในป่าใหญ่',V)
two(at('คุณคืองูที่ใครๆ ก็กลัว'),at('แต่ไม่มีใครรู้'),'ชาติที่ 1','คุณ = งูใหญ่',V)
big('คือพระศุกร์','วันเสาร์กับวันศุกร์','พระศุกร์!')
two(at('วันเสาร์กับวันศุกร์'),at('อีกชาติหนึ่ง'),'เสาร์ × ศุกร์','คู่ศัตรู',R)
two(at('อีกชาติหนึ่ง'),at('มีเพื่อนรักเป็นเศรษฐี'),'ชาติที่ 2','คุณ = พ่อค้า',V)
big('คือพระราหู','วันเสาร์กับวันพุธกลางคืน','พระราหู!')
two(at('วันเสาร์กับวันพุธกลางคืน'),at('ยุคนี้ก็ยังเหมือนเดิม'),'เสาร์ + พุธกลางคืน','คู่มิตร',G)
tip('หนึ่ง พูดตรงได้','สอง เหนื่อยก็บอก','1. พูดตรง แต่เติมน้ำตาล');tip('สอง เหนื่อยก็บอก','สาม ใครเข้าใจผิด','2. ไม่ต้องแบกคนเดียว');tip('สาม ใครเข้าใจผิด','จบครบทั้งแปดตอนแล้วนะคะ','3. ให้การกระทำพูดแทน')
two(at('จบครบทั้งแปดตอนแล้วนะคะ'),at('ไม่มีใครเป็นผู้ร้ายในทุกเรื่อง'),'ครบ 8 ตอน!','คู่มิตร คู่ศัตรู',V)
two(at('คุณเกิดวันไหน'),E,'คุณเกิดวันไหน?','คอมเมนต์บอกหน่อย',G)
for i,(ph,_) in enumerate(L):
    for j,p in enumerate(ph): add(PS[i][j],PS[i][j+1] if j+1<len(ph) else T[i+1],p,74,WH,1390,stroke=7)
add(0,E,'ภนว | AI Guide',30,(255,255,255,170),1862,stroke=2)
n=0;tc=0;fr=0;cuts=[]
for i,(_,sh) in enumerate(L):
    d=T[i+1]-T[i];assert abs(sum(x[2] for x in sh)-1)<.01,i
    for s,st,wt in sh:
        du=d*wt;cuts.append(tc);tc+=du;ef=round(tc*30)-fr;fr+=ef
        st0=st;st=max(0,min(st,9.95-du))
        if du>9.9 or st0-st>1.2: print('shift',i,s,st0,round(st,2),round(du,2))
        z="scale=1404:2496:flags=lanczos,crop=1080:1920:324:400" if s==7 and st<2 else 'scale=1404:2496:flags=lanczos,crop=1080:1920:162:576' if s==73 else 'scale=1230:2186:flags=lanczos,crop=1080:1920:20:150' if s==66 else "scale=1080:1920:flags=lanczos"
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{st:.3f}','-i',f's/herpick_sun_{s:02d}.mp4','-an','-vf',f"{z},setsar=1,fps=30,eq=saturation=1.06:brightness={.11 if s in(85,114) else .06 if s in(36,52,53,54,63,103,111,113,106,124,35,15) else .01},unsharp=5:5:0.5",'-frames:v',str(ef),'-c:v','libx264','-preset','ultrafast','-crf','12','-pix_fmt','yuv420p',f'o/satg{n:02d}.mp4'],check=True);n+=1
open('o/satl.txt','w').write(''.join(f"file 'satg{i:02d}.mp4'\n" for i in range(n)))
subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i o/satl.txt -c copy o/satbase.mp4',shell=True,check=True)
inp=['-i','o/satbase.mp4'];fc=['[0:v]null[b0]']
for j,(p,x,y,a,b) in enumerate(ov): inp+=['-i',p];fc.append(f"[b{j}][{j+1}:v]overlay={x}:{y}:enable='between(t,{a:.3f},{b-.001:.3f})'[b{j+1}]")
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map',f'[b{len(ov)}]','-t',f'{E:.2f}','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','o/satv.mp4'],check=True)
boom=[max(0,at(p)-.05) for p in ['คุณคือผู้ร้าย', 'ว่างูตัวนั้นแค่หิว', 'คือพระศุกร์', 'คือพระราหู', 'คนแรกที่มาถึง', 'จบครบทั้งแปดตอนแล้วนะคะ']]
wh=[at(p)-.3 for p in ['ในป่าใหญ่', 'คุณไล่ตามกบ', 'อีกชาติหนึ่ง', 'มีแต่คุณ', 'ยุคนี้ก็ยังเหมือนเดิม', 'จำไว้สามข้อ', 'คุณเกิดวันไหน']]
f=f"[1:a]atempo={S},aresample=48000,loudnorm=I=-16:TP=-2:LRA=9,aresample=48000,apad=whole_dur={E},asplit=2[v][k];[2:a]aresample=48000,volume=0.42,apad=whole_dur={E},atrim=0:{E},afade=t=out:st={E-2}:d=2[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=350[m];[3:a]aresample=48000,volume=0.5,asplit={len(boom)}"+''.join(f'[q{i}]' for i in range(len(boom)))+f";[4:a]aresample=48000,volume=0.35,asplit={len(wh)}"+''.join(f'[w{i}]' for i in range(len(wh)))+';'+''.join(f"[q{i}]adelay={int(t*1000)}:all=1[y{i}];" for i,t in enumerate(boom))+''.join(f"[w{i}]adelay={int(t*1000)}:all=1[x{i}];" for i,t in enumerate(wh))+"[v][m]"+''.join(f'[y{i}]' for i in range(len(boom)))+''.join(f'[x{i}]' for i in range(len(wh)))+f"amix=inputs={2+len(boom)+len(wh)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000[a]"
subprocess.run(['ffmpeg','-v','error','-y','-i','o/satv.mp4','-i',VO,'-i','a/monm.mp3','-i','a/boom.mp3','-i','a/wh.mp3','-filter_complex',f,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-t',f'{E:.2f}','-movflags','+faststart','HerPick_Saturday_big.mp4'],check=True)
print('E',round(E,2),n,len(ov),[round(t,1) for t in T])
