import json,re,subprocess,sys,os
src=open('build.py').read();ns={};exec(src[:src.index('# line:')],ns)
i=src.index('def txt(');exec(src[i:src.index('ov=[];T=[0]')],ns);txt=ns['txt']
S=1.04;VO=sys.argv[1]
R=(205,20,60,240);YL=(255,214,74,240);OR=(235,120,20,240);DK=(60,20,0,255);Y=(255,214,74,255);WH=(255,255,255,255)
L=[
(['สาววันจันทร์คะ','ศัตรูจากชาติที่แล้วของคุณ','อาจเป็นพ่อของคุณเอง'],[(31,2.2,1)]),
(['นิทานชาติเวรเล่าว่า','ชาติหนึ่งคุณเกิดเป็นเหยี่ยว'],[(32,.8,1)]),
(['ส่วนพระพฤหัสเกิดเป็นนกอีลุ้มตัวเล็กๆ'],[(33,7.0,1)]),
(['เหยี่ยวพุ่งลงมาสุดแรง'],[(32,5.6,1)]),
(['นกน้อยมุดหลบในรอยเท้าวัว'],[(33,.1,1)]),
(['เหยี่ยวเบรกไม่ทัน','กระแทกพื้นเต็มๆ'],[(33,2.7,1)]),
(['อีกชาติหนึ่ง','เกิดมาเป็นพ่อลูกกัน'],[(34,.2,1)]),
(['พ่อคือพระพฤหัส','อาจารย์ใหญ่ผู้รู้ทุกเรื่อง'],[(34,3,.35),(2,5.5,.65)]),
(['ลูกสาวแอบซ่อนคนรักไว้ในผอบทอง'],[(35,.1,1)]),
(['พ่อนั่งสมาธิเห็นหมด'],[(15,4.5,1)]),
(['แล้วบอกใบ้ให้ลูกเขยรู้'],[(28,.4,1)]),
(['ความลับแตก'],[(9,.8,1)]),
(['พ่อลูกเลยเป็นศัตรูกันข้ามชาติ'],[(27,3.2,.4),(27,7.6,.6)]),
(['แต่ยังมีอีกชาติค่ะ','คุณเกิดเป็นคนจน'],[(36,5.2,1)]),
(['ติดหนี้เศรษฐีจนต้องหนีไปซ่อน'],[(36,.4,1)]),
(['มีคนเอาที่ซ่อนไปบอก'],[(37,2.2,1)]),
(['เศรษฐีตามมาถึงตัว'],[(37,6.4,1)]),
(['ตอนนั้นเอง','หมาตัวหนึ่งกระโจนเข้ามา'],[(45,.2,.4),(45,1.8,.6)]),
(['กัดเศรษฐีไว้','ให้คุณหนีรอด'],[(45,5.0,.55),(36,.9,.45)]),
(['หมาตัวนั้น','เป็นหมาของเศรษฐีเองค่ะ'],[(39,.2,1)]),
(['มันแค่สงสารคุณ'],[(39,3.4,1)]),
(['และมันคือ','พระพุธ'],[(39,6.2,1)]),
(['ตำราจึงว่า','วันจันทร์กับวันพฤหัส','เป็นคู่ศัตรู'],[(40,2,.5),(40,5,.5)]),
(['วันจันทร์กับวันพุธกลางวัน','เป็นคู่มิตร'],[(46,6.4,1)]),
(['ยุคนี้ก็ยังเหมือนเดิม','วันจันทร์อ่อนโยน ขี้น้อยใจ'],[(41,6.4,1)]),
(['วันพฤหัสหวังดี แต่ชอบสอน'],[(41,1,1)]),
(['คุณอยากให้กอด','เขากลับให้คำแนะนำ'],[(41,3.2,1)]),
(['จำไว้สามข้อ','หนึ่ง น้อยใจให้บอก อย่ารอให้เดา'],[(42,.1,1)]),
(['สอง เขาบ่นเพราะห่วง'],[(42,3.6,1)]),
(['สาม ถ้าอยากให้แค่ฟัง','ก็พูดว่า ขอแค่ฟัง'],[(42,5.6,1)]),
(['แล้วเพื่อนวันพุธ','ที่ไม่เคยทิ้งคุณคือใครคะ'],[(46,1,1)]),
(['แท็กมาขอบคุณเขาหน่อย'],[(46,5.4,1)]),
(['ตอนหน้า','สาววันอังคารค่ะ'],[(44,4.6,1)]),
]
w=[x for x in json.load(open('a/mw.json')) if x['text'].strip() and not re.search(r'[\[\]a-z]',x['text'])]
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
    im,y=txt(*r,**k);bb=im.getbbox();p=f'o/M{len(ov)}.png';im.crop(bb).save(p);ov.append((p,bb[0],y+bb[1],a,b))
def two(a,b,t1,t2,c): add(a,b,t1,118,Y,300);add(a,b,t2,70,WH,430,pill=c)
BL=(40,80,170,240);G=(20,130,70,240)
add(0,T[1],'สาววันจันทร์',156,Y,330,stroke=12);add(0,T[1],'ใครคือศัตรู ใครช่วยชีวิต?',66,WH,485,pill=BL)
two(PS[1][1],T[2],'ชาติที่ 1','คุณ = เหยี่ยว',BL);add(T[2],T[3],'พระพฤหัส = นกอีลุ้ม',64,DK,330,pill=YL)
two(T[6],T[7],'ชาติที่ 2','พ่อ × ลูกสาว',OR)
two(T[13],T[14],'ชาติที่ 3','คุณ = คนจนหนีหนี้',BL)
add(PS[21][1],T[22],'พระพุธ!',130,Y,300)
two(PS[22][1],T[23],'จันทร์ × พฤหัส','คู่ศัตรู',R);two(T[23],T[24],'จันทร์ + พุธ','คู่มิตร',G)
for a0,b0,t0 in((PS[27][1],T[28],'1. น้อยใจให้บอก'),(T[28],T[29],'2. เขาบ่นเพราะห่วง'),(T[29],T[30],'3. พูดว่า ขอแค่ฟัง')): add(a0,b0,t0,84,DK,320,pill=YL)
add(T[31],T[32],'ขอบคุณนะ เพื่อนวันพุธ',92,Y,300)
two(T[32],E,'สาววันอังคาร','ตอนหน้า',(214,30,130,240))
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
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{st:.3f}','-i',f's/herpick_sun_{s:02d}.mp4','-an','-vf',f"{z},setsar=1,fps=30,eq=saturation=1.06:brightness={.05 if s in(15,27,35,36) else .01},unsharp=5:5:0.5",'-frames:v',str(ef),'-c:v','libx264','-preset','ultrafast','-crf','12','-pix_fmt','yuv420p',f'o/mg{n:02d}.mp4'],check=True);n+=1
open('o/ml.txt','w').write(''.join(f"file 'mg{i:02d}.mp4'\n" for i in range(n)))
subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i o/ml.txt -c copy o/mbase.mp4',shell=True,check=True)
inp=['-i','o/mbase.mp4'];fc=['[0:v]null[b0]']
for j,(p,x,y,a,b) in enumerate(ov): inp+=['-i',p];fc.append(f"[b{j}][{j+1}:v]overlay={x}:{y}:enable='between(t,{a:.3f},{b-.001:.3f})'[b{j+1}]")
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map',f'[b{len(ov)}]','-t',f'{E:.2f}','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','o/mv.mp4'],check=True)
boom=[T[5]+.5,T[11]+.2,T[17]+.5,PS[21][1]-.1,T[22]+2.4]
wh=[T[1]-.35,T[3]-.2,T[6]-.3,T[13]-.3,T[18]-.2,T[24]-.3,T[30]-.3,T[32]-.3]
f=f"[1:a]atempo={S},aresample=48000,loudnorm=I=-16:TP=-2:LRA=9,aresample=48000,apad=whole_dur={E},asplit=2[v][k];[2:a]aresample=48000,volume=0.42,apad=whole_dur={E},atrim=0:{E},afade=t=out:st={E-2}:d=2[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=350[m];[3:a]aresample=48000,volume=0.5,asplit={len(boom)}"+''.join(f'[q{i}]' for i in range(len(boom)))+f";[4:a]aresample=48000,volume=0.35,asplit={len(wh)}"+''.join(f'[w{i}]' for i in range(len(wh)))+';'+''.join(f"[q{i}]adelay={int(t*1000)}:all=1[y{i}];" for i,t in enumerate(boom))+''.join(f"[w{i}]adelay={int(t*1000)}:all=1[x{i}];" for i,t in enumerate(wh))+"[v][m]"+''.join(f'[y{i}]' for i in range(len(boom)))+''.join(f'[x{i}]' for i in range(len(wh)))+f"amix=inputs={2+len(boom)+len(wh)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000[a]"
subprocess.run(['ffmpeg','-v','error','-y','-i','o/mv.mp4','-i',VO,'-i','a/monm.mp3','-i','a/boom.mp3','-i','a/wh.mp3','-filter_complex',f,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-t',f'{E:.2f}','-movflags','+faststart','HerPick_Monday_v1.mp4'],check=True)
print('E',round(E,2),n,len(ov),[round(t,1) for t in T])
