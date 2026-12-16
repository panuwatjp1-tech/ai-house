import json,re,subprocess,sys,os
src=open('build.py').read();ns={};exec(src[:src.index('# line:')],ns)
i=src.index('def txt(');exec(src[i:src.index('ov=[];T=[0]')],ns);txt=ns['txt']
S=1.0;VO=sys.argv[1]
R=(205,20,60,240);YL=(255,214,74,240);OR=(235,120,20,240);DK=(60,20,0,255);Y=(255,214,74,255);WH=(255,255,255,255)
L=[
(['สาววันอังคารคะ','คุณรอดมาได้ในชาติที่แล้ว','เพราะผู้หญิงคนหนึ่ง'],[(51,2.6,1)]),
(['นิทานชาติเวรเล่าว่า','ชาติหนึ่งคุณเกิดเป็นกบตัวเล็กๆ'],[(52,0,1)]),
(['ส่วนพระเสาร์เกิดเป็นงูใหญ่'],[(53,6.6,1)]),
(['งูหิว','ไล่ล่ากบไปทั้งป่า'],[(52,3.6,1)]),
(['กบกระโดดหนีสุดชีวิต'],[(52,7.2,1)]),
(['แล้วมุดเข้าโพรงใต้ต้นไม้ใหญ่'],[(53,0,1)]),
(['แต่งูตามมาทัน','ขวางทางออกไว้ทางเดียว'],[(53,2.6,1)]),
(['ทันใดนั้น','ต้นไม้ก็ส่องแสง'],[(54,0,1)]),
(['นางไม้ก้าวออกมา'],[(54,2.2,1)]),
(['แล้วไล่งูไปจนลับตา'],[(54,4.2,1)]),
(['กบไม่เคยรู้จักเธอมาก่อนเลยค่ะ'],[(55,.2,1)]),
(['เธอแค่ทนเห็นคุณถูกรังแกไม่ได้'],[(55,3,1)]),
(['และนางไม้องค์นั้น','คือพระศุกร์'],[(55,6.4,1)]),
(['ตำราจึงว่า','วันอังคารกับวันศุกร์','เป็นคู่มิตร'],[(59,.6,.5),(59,5,.5)]),
(['แต่อีกชาติหนึ่ง','คุณกลับเป็นฝ่ายผิดเอง'],[(51,6,1)]),
(['คุณเกิดเป็นวิทยาธร','แอบรักภรรยาคนอื่น'],[(5,5.2,1)]),
(['จนถูกสามีเธอจับได้คาผอบทอง'],[(9,.6,1)]),
(['พระขรรค์ฟันลงไป'],[(21,1.6,1)]),
(['จักรเพชรก็สวนกลับมา'],[(22,.2,1)]),
(['สามีคนนั้น','คือพระอาทิตย์'],[(22,4.4,.5),(10,.2,.5)]),
(['วันอังคารกับวันอาทิตย์','จึงเป็นคู่ศัตรู'],[(10,5.6,1)]),
(['ยุคนี้ก็ยังเหมือนเดิม','ตำราว่าคุณเกิดจากกระบือ'],[(24,1.2,1)]),
(['ใจร้อน ตรง สู้ไม่ถอย'],[(44,4.8,1)]),
(['พิมพ์ไปแล้ว','ค่อยมานั่งเสียใจ'],[(56,.1,.45),(56,4.4,.55)]),
(['ส่วนเพื่อนวันศุกร์','ไม่เถียงสักคำ'],[(57,.2,1)]),
(['แค่ยื่นไอติมให้'],[(57,3.6,1)]),
(['คุณก็หายโกรธแล้ว'],[(57,7.4,1)]),
(['จำไว้สามข้อ','หนึ่ง โกรธอยู่ อย่าเพิ่งกดส่ง'],[(56,1.6,1)]),
(['สอง หายใจลึกๆ สามครั้ง'],[(58,2,1)]),
(['สาม เก็บแรงไว้สู้เรื่องที่คุ้ม'],[(58,6.4,1)]),
(['แล้วเพื่อนวันศุกร์','ที่ทำให้คุณใจเย็นได้','คือใครคะ'],[(59,7,.4),(57,5,.6)]),
(['แท็กมาเลี้ยงไอติมเขาหน่อย'],[(57,7.6,1)]),
(['ตอนหน้า','สาววันพุธ'],[(60,2.6,1)]),
(['คนที่เกิดกลางวัน กับกลางคืน','เป็นศัตรูกันเอง'],[(60,5.6,1)]),
]
w=[x for x in json.load(open('a/tw.json')) if x['text'].strip() and not re.search(r'[\[\]a-z]',x['text'])]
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
    im,y=txt(*r,**k);bb=im.getbbox();p=f'o/T{len(ov)}.png';im.crop(bb).save(p);ov.append((p,bb[0],y+bb[1],a,b))
def two(a,b,t1,t2,c): add(a,b,t1,118,Y,300);add(a,b,t2,70,WH,430,pill=c)
BL=(30,90,190,240);G=(20,130,70,240);PK=(214,30,130,240)
add(0,T[1],'สาววันอังคาร',156,Y,330,stroke=12);add(0,T[1],'ใครคือศัตรู ใครช่วยชีวิต?',66,WH,485,pill=PK)
two(PS[1][1],T[2],'ชาติที่ 1','คุณ = กบ',PK);add(T[2],T[3],'พระเสาร์ = งูใหญ่',70,DK,330,pill=YL)
add(PS[12][1],T[13],'พระศุกร์!',130,Y,300)
two(PS[13][1],T[14],'อังคาร + ศุกร์','คู่มิตร',G)
add(T[14],T[15],'ชาติที่ 2',118,Y,300);add(T[15],T[16],'คุณ = วิทยาธร',70,WH,330,pill=PK)
add(PS[19][1],T[20],'พระอาทิตย์!',130,Y,300)
two(T[20],T[21],'อังคาร × อาทิตย์','คู่ศัตรู',R)
two(PS[21][1],T[22],'สาวอังคาร','เกิดจากกระบือ',PK)
for a0,b0,t0 in((PS[27][1],T[28],'1. โกรธอยู่ อย่าเพิ่งกดส่ง'),(T[28],T[29],'2. หายใจลึกๆ 3 ครั้ง'),(T[29],T[30],'3. เก็บแรงไว้สู้เรื่องที่คุ้ม')): add(a0,b0,t0,78,DK,320,pill=YL)
add(T[31],T[32],'เลี้ยงไอติมเพื่อนวันศุกร์',92,Y,300)
two(T[32],E,'สาววันพุธ','ตอนหน้า',G)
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
        z="scale=1404:2496:flags=lanczos,crop=1080:1920:324:400" if s==7 and st<2 else "scale=1080:1920:flags=lanczos"
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{st:.3f}','-i',f's/herpick_sun_{s:02d}.mp4','-an','-vf',f"{z},setsar=1,fps=30,eq=saturation=1.06:brightness={.07 if s in(52,53,54) else .01},unsharp=5:5:0.5",'-frames:v',str(ef),'-c:v','libx264','-preset','ultrafast','-crf','12','-pix_fmt','yuv420p',f'o/tg{n:02d}.mp4'],check=True);n+=1
open('o/tl.txt','w').write(''.join(f"file 'tg{i:02d}.mp4'\n" for i in range(n)))
subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i o/tl.txt -c copy o/tbase.mp4',shell=True,check=True)
inp=['-i','o/tbase.mp4'];fc=['[0:v]null[b0]']
for j,(p,x,y,a,b) in enumerate(ov): inp+=['-i',p];fc.append(f"[b{j}][{j+1}:v]overlay={x}:{y}:enable='between(t,{a:.3f},{b-.001:.3f})'[b{j+1}]")
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map',f'[b{len(ov)}]','-t',f'{E:.2f}','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','o/tv.mp4'],check=True)
boom=[PS[7][1],T[9]+.3,PS[12][1]-.1,T[16]+.5,T[17]+.6,PS[19][1]-.1]
wh=[T[1]-.35,T[3]-.2,T[6]-.2,T[14]-.3,T[18]-.1,T[21]-.3,T[27]-.3,T[32]-.3]
f=f"[1:a]atempo={S},aresample=48000,loudnorm=I=-16:TP=-2:LRA=9,aresample=48000,apad=whole_dur={E},asplit=2[v][k];[2:a]aresample=48000,volume=0.42,apad=whole_dur={E},atrim=0:{E},afade=t=out:st={E-2}:d=2[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=350[m];[3:a]aresample=48000,volume=0.5,asplit={len(boom)}"+''.join(f'[q{i}]' for i in range(len(boom)))+f";[4:a]aresample=48000,volume=0.35,asplit={len(wh)}"+''.join(f'[w{i}]' for i in range(len(wh)))+';'+''.join(f"[q{i}]adelay={int(t*1000)}:all=1[y{i}];" for i,t in enumerate(boom))+''.join(f"[w{i}]adelay={int(t*1000)}:all=1[x{i}];" for i,t in enumerate(wh))+"[v][m]"+''.join(f'[y{i}]' for i in range(len(boom)))+''.join(f'[x{i}]' for i in range(len(wh)))+f"amix=inputs={2+len(boom)+len(wh)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000[a]"
subprocess.run(['ffmpeg','-v','error','-y','-i','o/tv.mp4','-i',VO,'-i','a/monm.mp3','-i','a/boom.mp3','-i','a/wh.mp3','-filter_complex',f,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-t',f'{E:.2f}','-movflags','+faststart','HerPick_Tuesday_HD.mp4'],check=True)
print('E',round(E,2),n,len(ov),[round(t,1) for t in T])
