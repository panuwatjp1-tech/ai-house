import json,re,subprocess,sys,os
src=open('build.py').read();ns={};exec(src[:src.index('# line:')],ns)
i=src.index('def txt(');exec(src[i:src.index('ov=[];T=[0]')],ns);txt=ns['txt']
S=1.02;VO=sys.argv[1]
R=(205,20,60,240);YL=(255,214,74,240);OR=(235,120,20,240);DK=(60,20,0,255);Y=(255,214,74,255);WH=(255,255,255,255)
L=[
(['สาววันพฤหัสคะ','ชาติที่แล้ว','คุณต้องเลือก'],[(101,2,1)]),
(['ระหว่างลูกสาวตัวเอง','กับความจริง'],[(101,7.2,1)]),
(['นิทานชาติเวรเล่าว่า','ชาติหนึ่งคุณเกิดเป็นนกอีลุ้มตัวเล็กๆ'],[(33,7,.45),(33,.2,.55)]),
(['ถูกเหยี่ยวไล่ล่า'],[(32,5.4,1)]),
(['คุณไม่สู้','แต่มุดเข้าไปในรอยเท้าวัว'],[(33,.6,1)]),
(['เหยี่ยวพุ่งลงมากระแทกพื้นเอง'],[(33,2.8,1)]),
(['คุณรอดมาได้','เพราะใช้สมอง'],[(33,7.2,1)]),
(['อีกชาติหนึ่ง','คุณเกิดเป็นอาจารย์ใหญ่'],[(2,1.5,1)]),
(['มีศิษย์รักหนึ่งคน','คุณไว้ใจเขามาก'],[(2,5,1)]),
(['ถึงกับยกลูกสาวให้'],[(3,6.6,1)]),
(['แต่วันหนึ่ง','คุณนั่งสมาธิ'],[(15,.8,1)]),
(['แล้วเห็นว่า','ลูกสาวแอบซ่อนชายอื่นไว้'],[(15,5.4,.35),(35,.6,.65)]),
(['ถ้าพูด','ลูกจะเกลียดคุณ'],[(102,1,1)]),
(['ถ้าเงียบ','ศิษย์จะถูกหลอกไปทั้งชีวิต'],[(102,6,1)]),
(['คุณเลือกความจริง'],[(15,8,1)]),
(['คุณส่งหมากสองคำให้ศิษย์','เป็นคำใบ้'],[(28,.3,.5),(28,4.4,.5)]),
(['แล้วความลับก็แตก'],[(9,.7,1)]),
(['ศิษย์คนนั้น','คือพระอาทิตย์'],[(2,7.4,1)]),
(['วันพฤหัสกับวันอาทิตย์','จึงเป็นคู่มิตร'],[(12,6,1)]),
(['ส่วนลูกสาวที่ไม่เคยให้อภัย'],[(103,0,.4),(103,3.6,.6)]),
(['คือพระจันทร์'],[(27,3.2,1)]),
(['วันพฤหัสกับวันจันทร์','จึงเป็นคู่ศัตรู'],[(40,4,1)]),
(['ยุคนี้ก็ยังเหมือนเดิม','วันพฤหัสใจดี มีเหตุผล'],[(104,.2,1)]),
(['ใครมีปัญหาก็วิ่งมาหา','แก้ให้ได้ทุกคน'],[(104,3.4,1)]),
(['ยกเว้นเรื่องของตัวเอง'],[(104,7,1)]),
(['จำไว้สามข้อ','หนึ่ง บางคนไม่ได้อยากได้คำตอบ'],[(105,1.2,1)]),
(['เขาอยากได้กอด'],[(105,7,1)]),
(['สอง ความจริงพูดได้','แต่เลือกเวลาหน่อย'],[(41,2,1)]),
(['สาม ดูแลคนอื่นแล้ว'],[(106,2.4,1)]),
(['อย่าลืมถามตัวเองว่าไหวไหม'],[(106,7.2,1)]),
(['แล้วเพื่อนวันอาทิตย์','ที่เชื่อใจคุณที่สุด','คือใครคะ'],[(107,1.4,1)]),
(['แท็กมาเลย'],[(107,6.4,1)]),
(['ตอนหน้า','สาววันศุกร์'],[(111,1.2,1)]),
(['ช่วยแค่กบตัวเดียว','แต่ได้ศัตรูข้ามชาติ'],[(111,4.2,1)]),
]
w=[x for x in json.load(open('a/thuw.json')) if x['text'].strip() and not re.search(r'[\[\]a-z]',x['text'])]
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
    im,y=txt(*r,**k);bb=im.getbbox();p=f'o/thu{len(ov)}.png';im.crop(bb).save(p);ov.append((p,bb[0],y+bb[1],a,b))
def two(a,b,t1,t2,c): add(a,b,t1,118,Y,300);add(a,b,t2,70,WH,430,pill=c)
G=(15,125,70,240);V=(95,40,165,240);O=(225,105,10,240);B=(20,120,200,240)
TM=[(p,PS[i][j] if i or j else 0) for i,(ph,_) in enumerate(L) for j,p in enumerate(ph)]
def at(p): return next(t for q,t in TM if q==p)
def hook(sub,title,end,c): add(0,at(end),title,140,Y,330,stroke=12);add(0,at(end),sub,62,WH,478,pill=c)
def big(a,b,t,s=130): add(at(a),at(b),t,s,Y,300)
def tip(a,b,t): add(at(a),at(b),t,78,DK,320,pill=YL)
hook('ใครเชื่อใจ ใครไม่ให้อภัย?','สาววันพฤหัส','นิทานชาติเวรเล่าว่า',O)
two(at('ชาติหนึ่งคุณเกิดเป็นนกอีลุ้มตัวเล็กๆ'),at('ถูกเหยี่ยวไล่ล่า'),'ชาติที่ 1','คุณ = นกอีลุ้ม',O)
two(at('อีกชาติหนึ่ง'),at('มีศิษย์รักหนึ่งคน'),'ชาติที่ 2','คุณ = อาจารย์ใหญ่',O)
big('คือพระอาทิตย์','วันพฤหัสกับวันอาทิตย์','พระอาทิตย์!')
two(at('วันพฤหัสกับวันอาทิตย์'),at('ส่วนลูกสาวที่ไม่เคยให้อภัย'),'พฤหัส + อาทิตย์','คู่มิตร',G)
big('คือพระจันทร์','วันพฤหัสกับวันจันทร์','พระจันทร์!')
two(at('วันพฤหัสกับวันจันทร์'),at('ยุคนี้ก็ยังเหมือนเดิม'),'พฤหัส × จันทร์','คู่ศัตรู',R)
tip('หนึ่ง บางคนไม่ได้อยากได้คำตอบ','สอง ความจริงพูดได้','1. เขาอยากได้กอด');tip('สอง ความจริงพูดได้','สาม ดูแลคนอื่นแล้ว','2. พูดให้ถูกเวลา');tip('สาม ดูแลคนอื่นแล้ว','แล้วเพื่อนวันอาทิตย์','3. ถามตัวเองว่าไหวไหม')
big('แท็กมาเลย','ตอนหน้า','แท็กเพื่อนวันอาทิตย์',96)
two(at('ตอนหน้า'),E,'สาววันศุกร์','ตอนหน้า',B)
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
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{st:.3f}','-i',f's/herpick_sun_{s:02d}.mp4','-an','-vf',f"{z},setsar=1,fps=30,eq=saturation=1.06:brightness={.11 if s in(85,114) else .06 if s in(36,52,53,54,63,103,111,113,106,124,35,15) else .01},unsharp=5:5:0.5",'-frames:v',str(ef),'-c:v','libx264','-preset','ultrafast','-crf','12','-pix_fmt','yuv420p',f'o/thug{n:02d}.mp4'],check=True);n+=1
open('o/thul.txt','w').write(''.join(f"file 'thug{i:02d}.mp4'\n" for i in range(n)))
subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i o/thul.txt -c copy o/thubase.mp4',shell=True,check=True)
inp=['-i','o/thubase.mp4'];fc=['[0:v]null[b0]']
for j,(p,x,y,a,b) in enumerate(ov): inp+=['-i',p];fc.append(f"[b{j}][{j+1}:v]overlay={x}:{y}:enable='between(t,{a:.3f},{b-.001:.3f})'[b{j+1}]")
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map',f'[b{len(ov)}]','-t',f'{E:.2f}','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','o/thuv.mp4'],check=True)
boom=[max(0,at(p)-.05) for p in ['กับความจริง', 'เหยี่ยวพุ่งลงมากระแทกพื้นเอง', 'แล้วความลับก็แตก', 'คือพระอาทิตย์', 'คือพระจันทร์']]
wh=[at(p)-.3 for p in ['นิทานชาติเวรเล่าว่า', 'ถูกเหยี่ยวไล่ล่า', 'อีกชาติหนึ่ง', 'แต่วันหนึ่ง', 'ยุคนี้ก็ยังเหมือนเดิม', 'จำไว้สามข้อ', 'ตอนหน้า']]
f=f"[1:a]atempo={S},aresample=48000,loudnorm=I=-16:TP=-2:LRA=9,aresample=48000,apad=whole_dur={E},asplit=2[v][k];[2:a]aresample=48000,volume=0.42,apad=whole_dur={E},atrim=0:{E},afade=t=out:st={E-2}:d=2[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=350[m];[3:a]aresample=48000,volume=0.5,asplit={len(boom)}"+''.join(f'[q{i}]' for i in range(len(boom)))+f";[4:a]aresample=48000,volume=0.35,asplit={len(wh)}"+''.join(f'[w{i}]' for i in range(len(wh)))+';'+''.join(f"[q{i}]adelay={int(t*1000)}:all=1[y{i}];" for i,t in enumerate(boom))+''.join(f"[w{i}]adelay={int(t*1000)}:all=1[x{i}];" for i,t in enumerate(wh))+"[v][m]"+''.join(f'[y{i}]' for i in range(len(boom)))+''.join(f'[x{i}]' for i in range(len(wh)))+f"amix=inputs={2+len(boom)+len(wh)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000[a]"
subprocess.run(['ffmpeg','-v','error','-y','-i','o/thuv.mp4','-i',VO,'-i','a/monm.mp3','-i','a/boom.mp3','-i','a/wh.mp3','-filter_complex',f,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-t',f'{E:.2f}','-movflags','+faststart','HerPick_Thursday_big.mp4'],check=True)
print('E',round(E,2),n,len(ov),[round(t,1) for t in T])
