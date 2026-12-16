import json,re,subprocess,sys,os
src=open('build.py').read();ns={};exec(src[:src.index('# line:')],ns)
i=src.index('def txt(');exec(src[i:src.index('ov=[];T=[0]')],ns);txt=ns['txt']
S=1.08;VO=sys.argv[1]
R=(205,20,60,240);YL=(255,214,74,240);OR=(235,120,20,240);DK=(60,20,0,255);Y=(255,214,74,255);WH=(255,255,255,255)
L=[
(['สาววันอาทิตย์คะ','คุณอาจมีศัตรู','มาตั้งแต่ชาติที่แล้ว'],[(13,1.6,1)]),
(['นิทานชาติเวรเล่าว่า','พระอาทิตย์เคยเกิดเป็นชายหนุ่ม','เป็นศิษย์รักของอาจารย์ใหญ่'],[(2,.2,.5),(2,4.4,.5)]),
(['อาจารย์คนนั้น คือพระพฤหัส','ท่านเอ็นดูมาก','ถึงกับยกลูกสาวให้'],[(2,7.6,.42),(3,1,.58)]),
(['ลูกสาวคือพระจันทร์ค่ะ','ชายหนุ่มหวงภรรยา','เลยซ่อนเธอไว้ในผอบทอง'],[(3,7,.4),(14,1.2,.6)]),
(['แต่พอเขาเข้าป่า','ก็มีคนแอบมาหาเธอทุกวัน'],[(5,2.2,.4),(5,5,.6)]),
(['อาจารย์นั่งสมาธิแล้วเห็นทุกอย่าง','แต่ไม่พูดตรงๆ','ท่านยื่นหมากให้ศิษย์ สองคำ'],[(15,2.4,.56),(28,.3,.44)]),
(['หมากสองคำ สำหรับคนสองคน','ชายหนุ่มรีบกลับบ้าน','เปิดผอบออกมา'],[(28,5,.22),(7,5.2,.22),(8,.8,.28),(8,7.2,.28)]),
(['คนที่ซ่อนอยู่ข้างใน','คือวิทยาธร','หรือพระอังคารนั่นเอง'],[(9,.6,1)]),
(['วิทยาธรตกใจ','ชักพระขรรค์ฟันโดนศีรษะชายหนุ่ม'],[(21,0,.3),(21,2.7,.7)]),
(['เขาเจ็บหนัก'],[(21,6.4,1)]),
(['แต่ขว้างจักรเพชรสวนกลับ'],[(22,.2,1)]),
(['โดนขาวิทยาธรเข้าเต็มๆ'],[(22,4.7,1)]),
(['แค้นนี้','เลยติดตัวข้ามชาติ'],[(10,.5,1)]),
(['ตั้งแต่นั้น ตำราจึงว่า','วันอาทิตย์กับวันอังคาร','เป็นคู่ศัตรู'],[(10,3.2,.5),(10,6.8,.5)]),
(['ส่วนวันพฤหัส คือคู่มิตร','คนที่กล้าเตือนคุณ','ในวันที่ไม่มีใครกล้า'],[(12,1,.5),(12,7,.5)]),
(['แล้วสาววันอาทิตย์ยุคนี้ล่ะคะ'],[(23,.2,1)]),
(['ตำราว่าคุณเกิดจากราชสีห์','ใจกว้าง เด็ดขาด ไม่ง้อใคร'],[(23,3.4,1)]),
(['ส่วนวันอังคารเกิดจากกระบือ','ใจร้อน ตรง ไม่ถอยใคร'],[(24,2,1)]),
(['ราชสีห์เจอกระบือ','เลยชนกันตั้งแต่ประโยคแรก'],[(25,3.4,1)]),
(['แต่คู่ศัตรูไม่ได้แปลว่าคบไม่ได้นะคะ','จำไว้สามข้อ'],[(11,.2,1)]),
(['หนึ่ง อย่าเถียงตอนโมโห'],[(26,.2,1)]),
(['สอง อย่าสั่ง ให้ชวน'],[(26,3.6,1)]),
(['สาม ใครผิดก่อน ขอโทษก่อน'],[(26,6.8,1)]),
(['มีเพื่อนสนิทเกิดวันอังคารไหมคะ','แท็กมาเลย ว่าใครยอมก่อน'],[(11,5.6,1)]),
(['แต่เรื่องยังไม่จบค่ะ'],[(27,.6,1)]),
(['เพราะคนที่กลายเป็นศัตรูกับอาจารย์','คือลูกสาวของท่านเอง'],[(27,3,1)]),
(['ตอนหน้า','สาววันจันทร์'],[(27,7.2,1)]),
]
w=[x for x in json.load(open('a/wx.json')) if x['text'].strip() and not re.search(r'[\[\]a-z]',x['text'])]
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
    im,y=txt(*r,**k);bb=im.getbbox();p=f'o/L{len(ov)}.png';im.crop(bb).save(p);ov.append((p,bb[0],y+bb[1],a,b))
def two(a,b,t1,t2,c): add(a,b,t1,118,Y,300);add(a,b,t2,70,WH,430,pill=c)
add(0,T[1],'สาววันอาทิตย์',150,Y,330,stroke=12);add(0,T[1],'ศัตรูจากชาติที่แล้วคือใคร?',66,WH,480,pill=R)
for a,b,s in[(PS[1][1],T[2],'พระอาทิตย์ = ศิษย์รัก'),(T[2],PS[2][1],'พระพฤหัส = อาจารย์'),(PS[2][1]+.2,PS[3][1],'พระจันทร์ = ลูกสาว'),(PS[7][2],T[8],'พระอังคาร!')]: add(a,b,s,64,DK,330,pill=YL)
two(PS[13][1],T[14],'อาทิตย์ × อังคาร','คู่ศัตรู',R);two(T[14],T[15],'อาทิตย์ + พฤหัส','คู่มิตร',OR)
two(T[16],PS[16][1],'สาวอาทิตย์','เกิดจากราชสีห์',OR);two(T[17],PS[17][1],'สาวอังคาร','เกิดจากกระบือ',(214,30,130,240))
for n,s in((20,'1. อย่าเถียงตอนโมโห'),(21,'2. อย่าสั่ง ให้ชวน'),(22,'3. ผิดก่อน ขอโทษก่อน')): add(T[n],T[n+1],s,84,DK,320,pill=YL)
add(T[23],T[24],'ใครยอมก่อน?',130,Y,320)
two(T[26],E,'สาววันจันทร์','ตอนหน้า',(40,80,170,240))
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
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{st:.3f}','-i',f's/herpick_sun_{s:02d}.mp4','-an','-vf',f"{z},setsar=1,fps=30,eq=saturation=1.06:brightness={.05 if s in(5,8,15,27) else .01},unsharp=5:5:0.5",'-frames:v',str(ef),'-c:v','libx264','-preset','ultrafast','-crf','12','-pix_fmt','yuv420p',f'o/sg{n:02d}.mp4'],check=True);n+=1
open('o/ll.txt','w').write(''.join(f"file 'sg{i:02d}.mp4'\n" for i in range(n)))
subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i o/ll.txt -c copy o/lbase.mp4',shell=True,check=True)
inp=['-i','o/lbase.mp4'];fc=['[0:v]null[b0]']
for j,(p,x,y,a,b) in enumerate(ov): inp+=['-i',p];fc.append(f"[b{j}][{j+1}:v]overlay={x}:{y}:enable='between(t,{a:.3f},{b-.001:.3f})'[b{j+1}]")
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map',f'[b{len(ov)}]','-t',f'{E:.2f}','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','o/lv.mp4'],check=True)
boom=[T[7]+.35,T[8]+(T[9]-T[8])*.3+.45,T[11]+1.1,T[18]+2.2]
wh=[T[1]-.35,T[6]-.3,T[10]+.2,T[13]-.3,T[15]-.3,T[17]-.3,T[24]-.3,T[26]-.3]
f=f"[1:a]atempo={S},aresample=48000,loudnorm=I=-16:TP=-2:LRA=9,aresample=48000,apad=whole_dur={E},asplit=2[v][k];[2:a]aresample=48000,asplit=4[a1][a2][a3][a4];[a1]atrim=0:44,asetpts=PTS-STARTPTS[c1];[a2]atrim=20:44,asetpts=PTS-STARTPTS[c2];[a3]atrim=43:60,asetpts=PTS-STARTPTS[c3];[a4]atrim=44:62,asetpts=PTS-STARTPTS[c4];[c1][c2]acrossfade=d=1.2[d1];[d1][c3]acrossfade=d=1.2[d2];[d2][c4]acrossfade=d=1.2,volume=0.42,apad=whole_dur={E},atrim=0:{E},afade=t=out:st={E-2}:d=2[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=350[m];[3:a]aresample=48000,volume=0.5,asplit={len(boom)}"+''.join(f'[q{i}]' for i in range(len(boom)))+f";[4:a]aresample=48000,volume=0.35,asplit={len(wh)}"+''.join(f'[w{i}]' for i in range(len(wh)))+';'+''.join(f"[q{i}]adelay={int(t*1000)}:all=1[y{i}];" for i,t in enumerate(boom))+''.join(f"[w{i}]adelay={int(t*1000)}:all=1[x{i}];" for i,t in enumerate(wh))+"[v][m]"+''.join(f'[y{i}]' for i in range(len(boom)))+''.join(f'[x{i}]' for i in range(len(wh)))+f"amix=inputs={2+len(boom)+len(wh)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000[a]"
subprocess.run(['ffmpeg','-v','error','-y','-i','o/lv.mp4','-i',VO,'-i','a/m.mp3','-i','a/boom.mp3','-i','a/wh.mp3','-filter_complex',f,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-t',f'{E:.2f}','-movflags','+faststart','HerPick_Sunday_full_v2.mp4'],check=True)
print('E',round(E,2),n,len(ov),[round(t,1) for t in T])
