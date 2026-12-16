import json,re,subprocess,sys,os
src=open('build.py').read();ns={};exec(src[:src.index('# line:')],ns)
i=src.index('def txt(');exec(src[i:src.index('ov=[];T=[0]')],ns);txt=ns['txt']
S=1.02;VO=sys.argv[1]
R=(205,20,60,240);YL=(255,214,74,240);OR=(235,120,20,240);DK=(60,20,0,255);Y=(255,214,74,255);WH=(255,255,255,255)
L=[
(['สาววันพุธกลางคืนคะ','ชาติที่แล้ว','คุณถูกหมาที่เลี้ยงมากับมือ กัด'],[(81,2.4,.75),(66,7.9,.25)]),
(['ตำนานเล่าว่า','ชาติหนึ่ง','คุณเกิดเป็นน้องคนสุดท้อง'],[(82,6.6,1)]),
(['วันทำบุญ','พี่คนโตถือขันทอง'],[(82,0,1)]),
(['พี่คนรองถือขันเงิน'],[(82,3.4,1)]),
(['พอถึงคุณ','เหลือแค่กะลา'],[(82,6.2,1)]),
(['พี่ทั้งสอง','คือพระอาทิตย์กับพระจันทร์'],[(82,1,1)]),
(['ส่วนน้องคนเล็ก','ที่ไม่มีใครเหลียวมอง'],[(83,1.6,1)]),
(['คือพระราหู','เทพของคุณ'],[(83,5.2,1)]),
(['อีกชาติหนึ่ง','คุณเกิดใหม่เป็นเศรษฐี'],[(62,.4,1)]),
(['มีคนจนมาขอยืมเงิน'],[(84,0,1)]),
(['คุณก็ให้'],[(84,3.2,1)]),
(['แต่พอถึงวันคืน','เขากลับหนีไป'],[(36,.2,1)]),
(['ทั้งเมืองไม่มีใครบอกคุณสักคำ'],[(85,3.4,1)]),
(['มีเพื่อนคนเดียว','ที่กล้ามาบอกความจริง'],[(86,.8,1)]),
(['คุณออกไปตามหนี้กลางสายฝน'],[(64,.2,1)]),
(['แต่หมาที่คุณป้อนข้าวทุกวัน'],[(62,3.4,1)]),
(['กลับกระโจนกัดคุณ'],[(66,7.9,.55),(73,.2,.45)]),
(['หมาตัวนั้น','คือพระพุธ'],[(73,6.4,1)]),
(['ตำราจึงว่า','พุธกลางคืนกับพุธกลางวัน','เป็นคู่ศัตรู'],[(68,.8,.45),(68,5,.55)]),
(['ส่วนเพื่อนคนเดียวที่อยู่ข้างคุณ'],[(86,5.4,1)]),
(['คือพระเสาร์'],[(87,.4,1)]),
(['วันเสาร์','จึงเป็นคู่มิตร'],[(87,2.6,1)]),
(['ยุคนี้ก็ยังเหมือนเดิม','พุธกลางคืน','หัวไว มองคนขาด'],[(89,0,.5),(89,4,.5)]),
(['ยิ่งห้าม ยิ่งอยากลอง'],[(88,5.3,1)]),
(['โกรธง่าย','แต่หายเร็ว'],[(92,.8,1)]),
(['และรักเพื่อนสุดใจ'],[(88,7.2,1)]),
(['จำไว้สามข้อ','หนึ่ง โดนเข้าใจผิด ให้อธิบาย','อย่าหายไปเงียบๆ'],[(90,0,1)]),
(['สอง คุณหายโกรธเร็ว','แต่คนฟังอาจยังเจ็บ'],[(92,3,1)]),
(['สาม เพื่อนที่กล้าพูดความจริง','เก็บไว้ให้ดี'],[(90,5,1)]),
(['แล้วเพื่อนวันเสาร์','ที่อยู่ข้างคุณเสมอ','คือใครคะ'],[(87,3.3,.4),(89,6.8,.6)]),
(['แท็กมาเลย'],[(90,8.3,1)]),
(['ตอนหน้า','สาววันพฤหัส'],[(91,2.6,1)]),
(['คนที่รู้ทุกเรื่อง','ยกเว้นเรื่องของตัวเอง'],[(91,5.6,1)]),
]
w=[x for x in json.load(open('a/nw.json')) if x['text'].strip() and not re.search(r'[\[\]a-z]',x['text'])]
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
    im,y=txt(*r,**k);bb=im.getbbox();p=f'o/N{len(ov)}.png';im.crop(bb).save(p);ov.append((p,bb[0],y+bb[1],a,b))
def two(a,b,t1,t2,c): add(a,b,t1,118,Y,300);add(a,b,t2,70,WH,430,pill=c)
G=(15,125,70,240);V=(95,40,165,240);O=(225,105,10,240)
add(0,T[1],'สาววันพุธกลางคืน',112,Y,330,stroke=12);add(0,T[1],'ใครกัดคุณ ใครไม่ทิ้งคุณ?',66,WH,470,pill=V)
two(T[1],T[2],'ชาติที่ 1','คุณ = น้องคนสุดท้อง',V)
add(PS[7][0],T[8],'พระราหู!',130,Y,300)
two(T[8],T[9],'ชาติที่ 2','คุณ = เศรษฐี',V)
add(PS[17][1],T[18],'พระพุธ!',130,Y,300)
two(PS[18][1],T[19],'กลางคืน × กลางวัน','คู่ศัตรู',R)
add(PS[20][0],T[21],'พระเสาร์!',130,Y,300)
two(T[21],T[22],'พุธกลางคืน + เสาร์','คู่มิตร',G)
add(PS[22][1],T[23],'พุธกลางคืน',76,WH,330,pill=V)
for a0,b0,t0 in((PS[26][1],T[27],'1. โดนเข้าใจผิด ให้อธิบาย'),(T[27],T[28],'2. คนฟังอาจยังเจ็บ'),(T[28],T[29],'3. เก็บเพื่อนที่พูดความจริง')): add(a0,b0,t0,78,DK,320,pill=YL)
add(T[30],T[31],'แท็กเพื่อนวันเสาร์',104,Y,300)
two(T[31],E,'สาววันพฤหัส','ตอนหน้า',O)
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
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{st:.3f}','-i',f's/herpick_sun_{s:02d}.mp4','-an','-vf',f"{z},setsar=1,fps=30,eq=saturation=1.06:brightness={.1 if s==85 else .06 if s in(36,63,64,65,72,73,81,83,90) else .01},unsharp=5:5:0.5",'-frames:v',str(ef),'-c:v','libx264','-preset','ultrafast','-crf','12','-pix_fmt','yuv420p',f'o/ng{n:02d}.mp4'],check=True);n+=1
open('o/nl.txt','w').write(''.join(f"file 'ng{i:02d}.mp4'\n" for i in range(n)))
subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i o/nl.txt -c copy o/nbase.mp4',shell=True,check=True)
inp=['-i','o/nbase.mp4'];fc=['[0:v]null[b0]']
for j,(p,x,y,a,b) in enumerate(ov): inp+=['-i',p];fc.append(f"[b{j}][{j+1}:v]overlay={x}:{y}:enable='between(t,{a:.3f},{b-.001:.3f})'[b{j+1}]")
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map',f'[b{len(ov)}]','-t',f'{E:.2f}','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','o/nv.mp4'],check=True)
boom=[PS[0][2]+.9,PS[7][0]-.1,T[16]+.5,PS[17][1]-.1,T[18]+2.4,PS[20][0]-.1]
wh=[T[1]-.3,T[2]-.2,T[8]-.3,T[11]-.2,T[14]-.2,T[22]-.3,T[26]-.3,T[31]-.3]
f=f"[1:a]atempo={S},aresample=48000,loudnorm=I=-16:TP=-2:LRA=9,aresample=48000,apad=whole_dur={E},asplit=2[v][k];[2:a]aresample=48000,volume=0.42,apad=whole_dur={E},atrim=0:{E},afade=t=out:st={E-2}:d=2[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=350[m];[3:a]aresample=48000,volume=0.5,asplit={len(boom)}"+''.join(f'[q{i}]' for i in range(len(boom)))+f";[4:a]aresample=48000,volume=0.35,asplit={len(wh)}"+''.join(f'[w{i}]' for i in range(len(wh)))+';'+''.join(f"[q{i}]adelay={int(t*1000)}:all=1[y{i}];" for i,t in enumerate(boom))+''.join(f"[w{i}]adelay={int(t*1000)}:all=1[x{i}];" for i,t in enumerate(wh))+"[v][m]"+''.join(f'[y{i}]' for i in range(len(boom)))+''.join(f'[x{i}]' for i in range(len(wh)))+f"amix=inputs={2+len(boom)+len(wh)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000[a]"
subprocess.run(['ffmpeg','-v','error','-y','-i','o/nv.mp4','-i',VO,'-i','a/monm.mp3','-i','a/boom.mp3','-i','a/wh.mp3','-filter_complex',f,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-t',f'{E:.2f}','-movflags','+faststart','HerPick_WedNight_big.mp4'],check=True)
print('E',round(E,2),n,len(ov),[round(t,1) for t in T])
