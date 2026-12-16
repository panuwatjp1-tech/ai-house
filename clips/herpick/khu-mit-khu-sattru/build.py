import subprocess,sys,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920
B='f/Kanit-Bold.ttf'
F=lambda s:ImageFont.truetype(B,s,layout_engine=ImageFont.Layout.RAQM)
# line: (duration, phrases, shots[(src,start,weight)])
L=[
(4.2,['สาววันอาทิตย์คะ','คุณอาจมีศัตรู','มาตั้งแต่ชาติที่แล้ว'],[(13,1.6,1)]),
(6.2,['นิทานชาติเวรเล่าว่า','พระอาทิตย์เคยเกิดเป็นชายหนุ่ม','เป็นศิษย์รักของอาจารย์ใหญ่'],[(2,0.2,.5),(2,4.4,.5)]),
(5.2,['อาจารย์คนนั้น คือพระพฤหัส','ท่านเอ็นดูมาก','ถึงกับยกลูกสาวให้'],[(2,7.6,.42),(3,1.0,.58)]),
(5.8,['ลูกสาวคือพระจันทร์ค่ะ','ชายหนุ่มหวงภรรยา','เลยซ่อนเธอไว้ในผอบทอง'],[(3,7.0,.4),(14,1.2,.6)]),
(4.4,['แต่พอเขาเข้าป่า','ก็มีคนแอบมาหาเธอทุกวัน'],[(5,2.2,.4),(5,5.0,.6)]),
(6.0,['อาจารย์นั่งสมาธิแล้วเห็นทุกอย่าง','แต่ไม่พูดตรงๆ','ท่านยื่นหมากให้ศิษย์ สองคำ'],[(15,2.4,.58),(7,0.1,.42)]),
(5.6,['หมากสองคำ สำหรับคนสองคน','ชายหนุ่มรีบกลับบ้าน','เปิดผอบออกมา'],[(7,4.6,.42),(8,0.8,.3),(8,7.2,.28)]),
(4.6,['คนที่ซ่อนอยู่ข้างใน','คือวิทยาธร','หรือพระอังคารนั่นเอง'],[(9,0.6,1)]),
(4.6,['ตั้งแต่นั้น ตำราจึงว่า','วันอาทิตย์กับวันอังคาร','เป็นคู่ศัตรู'],[(10,0.5,.6),(10,6.5,.4)]),
(4.8,['ส่วนวันพฤหัส คือคู่มิตร','คนที่กล้าเตือนคุณ','ในวันที่ไม่มีใครกล้า'],[(12,1.0,.5),(12,7.0,.5)]),
(6.0,['แต่คู่ศัตรูไม่ได้แปลว่าคบไม่ได้นะคะ','แค่ใจร้อนทั้งคู่','ต้องมีคนยอมก่อน'],[(11,0.2,.55),(11,3.6,.45)]),
(4.2,['มีเพื่อนสนิทเกิดวันอังคารไหมคะ','แท็กมาเลย ว่าใครยอมก่อน'],[(11,5.8,1)]),
]
if len(sys.argv)>1:
    for i,d in enumerate(json.load(open(sys.argv[1]))): L[i]=(d,)+L[i][1:]
def txt(s,size,fill,y,stroke=8,pill=None,maxw=960):
    while F(size).getlength(s)>maxw: size-=2
    im=Image.new('RGBA',(W,int(size*2.4)),(0,0,0,0));d=ImageDraw.Draw(im);c=(W//2,im.height//2)
    if pill:
        w=F(size).getlength(s)/2+40;d.rounded_rectangle((c[0]-w,c[1]-size*.85,c[0]+w,c[1]+size*.85),int(size*.85),fill=pill);d.text(c,s,font=F(size),fill=fill,anchor='mm')
    else:
        sh=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(sh).text((c[0],c[1]+5),s,font=F(size),fill=(0,0,0,230),anchor='mm',stroke_width=stroke+3,stroke_fill=(0,0,0,230))
        im=sh.filter(ImageFilter.GaussianBlur(7));ImageDraw.Draw(im).text(c,s,font=F(size),fill=fill,anchor='mm',stroke_width=stroke,stroke_fill=(25,8,20,255))
    return im,int(y-im.height/2)
Y=(255,214,74,255);WH=(255,255,255,255)
ov=[];T=[0]
for l in L:T.append(T[-1]+l[0])
END=T[-1]
def add(a,b,*r,**k):
    im,y=txt(*r,**k);p=f'o/t{len(ov)}.png';bb=im.getbbox();im.crop(bb).save(p);ov.append((p,bb[0],y+bb[1],a,b))
add(0,T[1],'สาววันอาทิตย์',150,Y,330,stroke=12)
add(0,T[1],'ศัตรูจากชาติที่แล้วคือใคร?',66,WH,480,pill=(205,20,60,240))
tags=[(T[1]+1.6,T[2],'พระอาทิตย์ = ศิษย์รัก'),(T[2],T[3]-3,'พระพฤหัส = อาจารย์'),(T[2]+2.3,T[4]-3.5,'พระจันทร์ = ลูกสาว'),(T[7]+2.2,T[8],'พระอังคาร!'),]
for a,b,s in tags: add(a,b,s,64,(60,20,0,255),330,pill=(255,214,74,240))
add(T[8]+1.2,T[9],'อาทิตย์ × อังคาร',120,Y,300);add(T[8]+1.2,T[9],'คู่ศัตรู',72,WH,430,pill=(205,20,60,240))
add(T[9],T[10],'อาทิตย์ + พฤหัส',120,Y,300);add(T[9],T[10],'คู่มิตร',72,WH,430,pill=(235,120,20,240))
add(T[11],END,'ใครยอมก่อน?',130,Y,320)
for i,(d,ph,_) in enumerate(L):
    n=[len(p)+3 for p in ph];t=T[i]
    for p,k in zip(ph,n):
        e=t+d*k/sum(n);add(t,e,p,74,WH,1390,stroke=7);t=e
add(0,END,'ภนว | AI Guide',30,(255,255,255,170),1862,stroke=2)
inp=[];fc=[];n=0;tc=0.0;fr=0
for d,_,sh in L:
    for s,st,w in sh:
        du=d*w;tc+=du;ef=round(tc*30)-fr;fr+=ef
        if st+du>9.95: st=max(0,9.95-du)
        z="scale=1080:1920:flags=lanczos"
        if s==7 and st<2: z="scale=1404:2496:flags=lanczos,crop=1080:1920:324:400"
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{st:.3f}','-i',f's/herpick_sun_{s:02d}.mp4','-an','-vf',f"{z},setsar=1,fps=30,eq=saturation=1.06:brightness={0.05 if s in(5,8,15) else 0.01},unsharp=5:5:0.5",'-frames:v',str(ef),'-c:v','libx264','-preset','ultrafast','-crf','12','-pix_fmt','yuv420p',f'o/seg{n:02d}.mp4'],check=True)
        n+=1
open('o/l.txt','w').write(''.join(f"file 'seg{i:02d}.mp4'\n" for i in range(n)))
subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i o/l.txt -c copy o/base.mp4',shell=True,check=True)
inp=['-i','o/base.mp4'];fc=['[0:v]null[b0]'];n=1
for j,(p,x,y,a,b) in enumerate(ov):
    inp+=['-i',p];fc.append(f"[b{j}][{n+j}:v]overlay={x}:{y}:enable='between(t,{a:.3f},{b-.001:.3f})'[b{j+1}]")
cmd=['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map',f'[b{len(ov)}]','-t',f'{END:.2f}','-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p','-movflags','+faststart','o/preview.mp4']
subprocess.run(cmd,check=True);print(END,n,len(ov))
