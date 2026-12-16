import json,re,subprocess,sys,os
src=open('build.py').read();ns={};exec(src[:src.index('# line:')],ns)
i=src.index('def txt(');exec(src[i:src.index('ov=[];T=[0]')],ns);txt=ns['txt']
S=1.02;VO=sys.argv[1]
R=(205,20,60,240);YL=(255,214,74,240);OR=(235,120,20,240);DK=(60,20,0,255);Y=(255,214,74,255);WH=(255,255,255,255)
L=[
(['สาววันพุธคะ','ชาติที่แล้ว','คุณกัดเจ้านายตัวเอง'],[(61,3.4,1)]),
(['เพื่อช่วยคนแปลกหน้าคนหนึ่ง'],[(61,7.6,1)]),
(['นิทานชาติเวรเล่าว่า','ชาติหนึ่งคุณเกิดเป็นหมา','เฝ้าบ้านเศรษฐี'],[(62,0,1)]),
(['มีข้าวกิน มีที่นอน','ไม่เคยลำบากเลยค่ะ'],[(62,5.4,1)]),
(['แต่วันหนึ่ง','คนจนที่ติดหนี้เศรษฐี'],[(36,.2,1)]),
(['หนีไปซ่อนตัว'],[(36,3.2,1)]),
(['พ่อค้าเพื่อนเศรษฐีเห็นเข้า','เลยรีบเอาที่ซ่อนมาบอก'],[(63,0,1)]),
(['เศรษฐีโกรธจัด'],[(63,6.3,1)]),
(['คว้าคบไฟออกตามล่า'],[(64,.2,1)]),
(['คุณวิ่งตามเจ้านายไป'],[(64,3.2,1)]),
(['แล้วก็ได้เห็น','คนจนตัวสั่นอยู่กลางสายฝน'],[(36,6,1)]),
(['ข้างหนึ่งคือคนที่ให้ข้าวคุณ'],[(65,0,1)]),
(['อีกข้าง','คือคนที่ไม่มีใครเลย'],[(65,3.6,1)]),
(['แล้วคุณก็เลือก'],[(65,7.8,1)]),
(['คุณกระโจนกัดเจ้านายตัวเอง'],[(66,7.9,.55),(73,.2,.45)]),
(['ให้คนจนหนีรอดไปได้'],[(73,2.4,.5),(36,.9,.5)]),
(['คนจนคนนั้น','คือพระจันทร์'],[(39,4.4,1)]),
(['วันพุธกับวันจันทร์','จึงเป็นคู่มิตร'],[(46,6.2,1)]),
(['ส่วนเจ้านายที่ถูกคุณกัด'],[(73,6.4,1)]),
(['คือพระราหู'],[(67,1.8,1)]),
(['เทพของคนที่เกิดวันพุธ','ตอนกลางคืน'],[(67,6,1)]),
(['ตำราจึงว่า','พุธกลางวันกับพุธกลางคืน','เป็นคู่ศัตรู'],[(68,.8,.45),(68,5,.55)]),
(['ยุคนี้ก็ยังเหมือนเดิม','พุธกลางวัน','พูดเก่ง คิดรอบคอบ'],[(69,0,.7),(70,7.4,.3)]),
(['แต่ตกใจง่าย'],[(69,5.1,1)]),
(['พุธกลางคืน','ยิ่งห้ามเหมือนยิ่งยุ'],[(69,2,1)]),
(['คนหนึ่งวางแผน'],[(68,7.6,1)]),
(['อีกคนเปลี่ยนแผน'],[(69,3.7,1)]),
(['จำไว้สามข้อ','หนึ่ง สงสารเขา','อย่าลืมดูแลตัวเอง'],[(70,.2,.5),(70,5.4,.5)]),
(['สอง ไม่สบายใจให้พูด','อย่าเก็บไว้คิดคนเดียว'],[(71,.2,1)]),
(['สาม เจอคนคิดต่าง','ให้ถามก่อนเถียง'],[(71,6,1)]),
(['แล้วคุณเกิดวันพุธ','กลางวันหรือกลางคืนคะ'],[(68,2.4,1)]),
(['คอมเมนต์มาเลย'],[(61,5.5,1)]),
(['เพราะเรื่องนี้','มีอีกด้านที่คุณยังไม่เคยฟัง'],[(72,.6,1)]),
(['ตอนหน้า','สาววันพุธกลางคืน'],[(72,6.4,1)]),
]
w=[x for x in json.load(open('a/ww.json')) if x['text'].strip() and not re.search(r'[\[\]a-z]',x['text'])]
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
    im,y=txt(*r,**k);bb=im.getbbox();p=f'o/W{len(ov)}.png';im.crop(bb).save(p);ov.append((p,bb[0],y+bb[1],a,b))
def two(a,b,t1,t2,c): add(a,b,t1,118,Y,300);add(a,b,t2,70,WH,430,pill=c)
G=(15,125,70,240);V=(95,40,165,240)
add(0,T[2],'สาววันพุธ',156,Y,330,stroke=12);add(0,T[2],'กัดเจ้านาย เพื่อช่วยใคร?',66,WH,485,pill=G)
two(PS[2][1],T[3],'ชาติที่แล้ว','คุณ = หมาเฝ้าบ้าน',G)
add(PS[4][1],T[5],'คนจน = ลูกหนี้',70,DK,330,pill=YL)
add(PS[16][1],T[17],'พระจันทร์!',130,Y,300)
two(T[17],T[18],'พุธ + จันทร์','คู่มิตร',G)
add(PS[19][0],T[20],'พระราหู!',130,Y,300)
two(T[20],T[21],'พระราหู','เทพของคนพุธกลางคืน',V)
two(PS[21][1],T[22],'กลางวัน × กลางคืน','คู่ศัตรู',R)
add(PS[22][1],T[24],'พุธกลางวัน',76,WH,330,pill=G);add(T[24],T[25],'พุธกลางคืน',76,WH,330,pill=V)
for a0,b0,t0 in((PS[27][1],T[28],'1. สงสารเขา อย่าลืมตัวเอง'),(T[28],T[29],'2. ไม่สบายใจให้พูด'),(T[29],T[30],'3. ถามก่อนเถียง')): add(a0,b0,t0,78,DK,320,pill=YL)
two(T[30],T[32],'กลางวัน หรือ กลางคืน?','คอมเมนต์บอกหน่อย',G)
two(T[33],E,'สาววันพุธกลางคืน','ตอนหน้า',V)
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
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{st:.3f}','-i',f's/herpick_sun_{s:02d}.mp4','-an','-vf',f"{z},setsar=1,fps=30,eq=saturation=1.06:brightness={.06 if s in(36,63,64,65,72,73) else .01},unsharp=5:5:0.5",'-frames:v',str(ef),'-c:v','libx264','-preset','ultrafast','-crf','12','-pix_fmt','yuv420p',f'o/wg{n:02d}.mp4'],check=True);n+=1
open('o/wl.txt','w').write(''.join(f"file 'wg{i:02d}.mp4'\n" for i in range(n)))
subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i o/wl.txt -c copy o/wbase.mp4',shell=True,check=True)
inp=['-i','o/wbase.mp4'];fc=['[0:v]null[b0]']
for j,(p,x,y,a,b) in enumerate(ov): inp+=['-i',p];fc.append(f"[b{j}][{j+1}:v]overlay={x}:{y}:enable='between(t,{a:.3f},{b-.001:.3f})'[b{j+1}]")
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map',f'[b{len(ov)}]','-t',f'{E:.2f}','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','o/wv.mp4'],check=True)
boom=[PS[0][2],T[7]+.2,T[13],T[14]+.9,PS[19][0]-.1,T[21]+2.4]
wh=[T[2]-.35,T[4]-.2,T[8]-.2,T[14]-.2,T[18]-.2,T[22]-.3,T[26]-.2,T[32]-.3]
f=f"[1:a]atempo={S},aresample=48000,loudnorm=I=-16:TP=-2:LRA=9,aresample=48000,apad=whole_dur={E},asplit=2[v][k];[2:a]aresample=48000,volume=0.42,apad=whole_dur={E},atrim=0:{E},afade=t=out:st={E-2}:d=2[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=350[m];[3:a]aresample=48000,volume=0.5,asplit={len(boom)}"+''.join(f'[q{i}]' for i in range(len(boom)))+f";[4:a]aresample=48000,volume=0.35,asplit={len(wh)}"+''.join(f'[w{i}]' for i in range(len(wh)))+';'+''.join(f"[q{i}]adelay={int(t*1000)}:all=1[y{i}];" for i,t in enumerate(boom))+''.join(f"[w{i}]adelay={int(t*1000)}:all=1[x{i}];" for i,t in enumerate(wh))+"[v][m]"+''.join(f'[y{i}]' for i in range(len(boom)))+''.join(f'[x{i}]' for i in range(len(wh)))+f"amix=inputs={2+len(boom)+len(wh)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000[a]"
subprocess.run(['ffmpeg','-v','error','-y','-i','o/wv.mp4','-i',VO,'-i','a/monm.mp3','-i','a/boom.mp3','-i','a/wh.mp3','-filter_complex',f,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-t',f'{E:.2f}','-movflags','+faststart','HerPick_Wednesday_big.mp4'],check=True)
print('E',round(E,2),n,len(ov),[round(t,1) for t in T])
