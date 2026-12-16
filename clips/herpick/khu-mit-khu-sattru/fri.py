import json,re,subprocess,sys,os
src=open('build.py').read();ns={};exec(src[:src.index('# line:')],ns)
i=src.index('def txt(');exec(src[i:src.index('ov=[];T=[0]')],ns);txt=ns['txt']
S=1.02;VO=sys.argv[1]
R=(205,20,60,240);YL=(255,214,74,240);OR=(235,120,20,240);DK=(60,20,0,255);Y=(255,214,74,255);WH=(255,255,255,255)
L=[
(['สาววันศุกร์คะ','ชาติที่แล้ว','คุณช่วยกบแค่ตัวเดียว'],[(111,1.2,1)]),
(['แต่ได้ศัตรูข้ามชาติ'],[(111,5,1)]),
(['นิทานชาติเวรเล่าว่า','ชาติหนึ่ง','คุณเกิดเป็นนางไม้'],[(112,0,1)]),
(['อยู่ในต้นไม้ใหญ่กลางป่า'],[(54,0,1)]),
(['สวย สงบ','ไม่เคยยุ่งเรื่องของใคร'],[(112,4,1)]),
(['จนวันหนึ่ง','กบตัวเล็กๆ วิ่งหนีตาย'],[(52,2,1)]),
(['เข้ามาหลบใต้รากไม้ของคุณ'],[(53,0,1)]),
(['ข้างหลังมัน','คืองูใหญ่ที่กำลังหิว'],[(53,5,1)]),
(['คุณจะทำเป็นไม่เห็นก็ได้ค่ะ','ป่าก็เป็นแบบนี้ทุกวัน'],[(112,6.2,1)]),
(['แต่กบเงยหน้ามองคุณ'],[(53,1.2,1)]),
(['ตาคู่นั้นไม่มีใครให้พึ่งแล้ว'],[(52,7.4,1)]),
(['คุณเลยก้าวออกจากต้นไม้'],[(54,1.6,1)]),
(['แล้วไล่งูไป'],[(54,4.2,1)]),
(['กบตัวนั้น','คือพระอังคาร'],[(55,5.6,1)]),
(['วันศุกร์กับวันอังคาร','จึงเป็นคู่มิตร'],[(59,.8,1)]),
(['แต่งูหันกลับมามองคุณ','แล้วจำหน้าคุณไว้'],[(113,6,1)]),
(['งูตัวนั้น','คือพระเสาร์'],[(123,3,1)]),
(['วันศุกร์กับวันเสาร์','จึงเป็นคู่ศัตรู'],[(115,4,1)]),
(['ยุคนี้ก็ยังเหมือนเดิม','วันศุกร์มีเสน่ห์ พูดเพราะ'],[(116,0,1)]),
(['ใครอยู่ใกล้ก็สบายใจ'],[(57,7.4,1)]),
(['แต่ถ้าใครทำให้เจ็บ','ปากบอกไม่เป็นไร'],[(116,2,1)]),
(['ในใจจำได้ทุกคำ'],[(116,4.5,1)]),
(['จำไว้สามข้อ','หนึ่ง เจ็บก็บอกว่าเจ็บ','อย่าบอกว่าไม่เป็นไร'],[(117,2.6,1)]),
(['สอง ช่วยคนได้','แต่ไม่ต้องช่วยทุกคน'],[(57,.4,1)]),
(['สาม ให้อภัยไม่ได้แปลว่า','ต้องกลับไปสนิท'],[(117,6.4,1)]),
(['แล้วเพื่อนวันอังคาร','ที่คุณเคยช่วยไว้','คือใครคะ'],[(59,5,.5),(57,4,.5)]),
(['แท็กมาทวงบุญคุณหน่อย'],[(57,7.6,1)]),
(['แต่เดี๋ยวก่อนค่ะ'],[(114,3.4,1)]),
(['งูตัวนั้น','อาจไม่ใช่ผู้ร้ายอย่างที่ทุกคนคิด'],[(114,4.8,1)]),
(['ตอนหน้า ตอนจบ','สาววันเสาร์'],[(121,2,.45),(121,7,.55)]),
]
w=[x for x in json.load(open('a/friw.json')) if x['text'].strip() and not re.search(r'[\[\]a-z]',x['text'])]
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
    im,y=txt(*r,**k);bb=im.getbbox();p=f'o/fri{len(ov)}.png';im.crop(bb).save(p);ov.append((p,bb[0],y+bb[1],a,b))
def two(a,b,t1,t2,c): add(a,b,t1,118,Y,300);add(a,b,t2,70,WH,430,pill=c)
G=(15,125,70,240);V=(95,40,165,240);O=(225,105,10,240);B=(20,120,200,240)
TM=[(p,PS[i][j] if i or j else 0) for i,(ph,_) in enumerate(L) for j,p in enumerate(ph)]
def at(p): return next(t for q,t in TM if q==p)
def hook(sub,title,end,c): add(0,at(end),title,140,Y,330,stroke=12);add(0,at(end),sub,62,WH,478,pill=c)
def big(a,b,t,s=130): add(at(a),at(b),t,s,Y,300)
def tip(a,b,t): add(at(a),at(b),t,78,DK,320,pill=YL)
hook('ช่วยกบ แต่ได้ศัตรู?','สาววันศุกร์','นิทานชาติเวรเล่าว่า',B)
two(at('คุณเกิดเป็นนางไม้'),at('สวย สงบ'),'ชาติที่แล้ว','คุณ = นางไม้',B)
big('คือพระอังคาร','วันศุกร์กับวันอังคาร','พระอังคาร!')
two(at('วันศุกร์กับวันอังคาร'),at('แต่งูหันกลับมามองคุณ'),'ศุกร์ + อังคาร','คู่มิตร',G)
big('คือพระเสาร์','วันศุกร์กับวันเสาร์','พระเสาร์!')
two(at('วันศุกร์กับวันเสาร์'),at('ยุคนี้ก็ยังเหมือนเดิม'),'ศุกร์ × เสาร์','คู่ศัตรู',R)
tip('หนึ่ง เจ็บก็บอกว่าเจ็บ','สอง ช่วยคนได้','1. เจ็บก็บอกว่าเจ็บ');tip('สอง ช่วยคนได้','สาม ให้อภัยไม่ได้แปลว่า','2. ไม่ต้องช่วยทุกคน');tip('สาม ให้อภัยไม่ได้แปลว่า','แล้วเพื่อนวันอังคาร','3. ให้อภัย ไม่เท่ากับ สนิท')
big('แท็กมาทวงบุญคุณหน่อย','แต่เดี๋ยวก่อนค่ะ','แท็กเพื่อนวันอังคาร',100)
two(at('ตอนหน้า ตอนจบ'),E,'สาววันเสาร์','ตอนหน้า ตอนจบ',V)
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
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{st:.3f}','-i',f's/herpick_sun_{s:02d}.mp4','-an','-vf',f"{z},setsar=1,fps=30,eq=saturation=1.06:brightness={.11 if s in(85,114) else .06 if s in(36,52,53,54,63,103,111,113,106,124,35,15) else .01},unsharp=5:5:0.5",'-frames:v',str(ef),'-c:v','libx264','-preset','ultrafast','-crf','12','-pix_fmt','yuv420p',f'o/frig{n:02d}.mp4'],check=True);n+=1
open('o/fril.txt','w').write(''.join(f"file 'frig{i:02d}.mp4'\n" for i in range(n)))
subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i o/fril.txt -c copy o/fribase.mp4',shell=True,check=True)
inp=['-i','o/fribase.mp4'];fc=['[0:v]null[b0]']
for j,(p,x,y,a,b) in enumerate(ov): inp+=['-i',p];fc.append(f"[b{j}][{j+1}:v]overlay={x}:{y}:enable='between(t,{a:.3f},{b-.001:.3f})'[b{j+1}]")
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map',f'[b{len(ov)}]','-t',f'{E:.2f}','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','o/friv.mp4'],check=True)
boom=[max(0,at(p)-.05) for p in ['แต่ได้ศัตรูข้ามชาติ', 'แล้วไล่งูไป', 'คือพระอังคาร', 'คือพระเสาร์', 'ในใจจำได้ทุกคำ']]
wh=[at(p)-.3 for p in ['นิทานชาติเวรเล่าว่า', 'จนวันหนึ่ง', 'ข้างหลังมัน', 'แต่งูหันกลับมามองคุณ', 'ยุคนี้ก็ยังเหมือนเดิม', 'จำไว้สามข้อ', 'แต่เดี๋ยวก่อนค่ะ', 'ตอนหน้า ตอนจบ']]
f=f"[1:a]atempo={S},aresample=48000,loudnorm=I=-16:TP=-2:LRA=9,aresample=48000,apad=whole_dur={E},asplit=2[v][k];[2:a]aresample=48000,volume=0.42,apad=whole_dur={E},atrim=0:{E},afade=t=out:st={E-2}:d=2[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=350[m];[3:a]aresample=48000,volume=0.5,asplit={len(boom)}"+''.join(f'[q{i}]' for i in range(len(boom)))+f";[4:a]aresample=48000,volume=0.35,asplit={len(wh)}"+''.join(f'[w{i}]' for i in range(len(wh)))+';'+''.join(f"[q{i}]adelay={int(t*1000)}:all=1[y{i}];" for i,t in enumerate(boom))+''.join(f"[w{i}]adelay={int(t*1000)}:all=1[x{i}];" for i,t in enumerate(wh))+"[v][m]"+''.join(f'[y{i}]' for i in range(len(boom)))+''.join(f'[x{i}]' for i in range(len(wh)))+f"amix=inputs={2+len(boom)+len(wh)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000[a]"
subprocess.run(['ffmpeg','-v','error','-y','-i','o/friv.mp4','-i',VO,'-i','a/monm.mp3','-i','a/boom.mp3','-i','a/wh.mp3','-filter_complex',f,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-t',f'{E:.2f}','-movflags','+faststart','HerPick_Friday_big.mp4'],check=True)
print('E',round(E,2),n,len(ov),[round(t,1) for t in T])
