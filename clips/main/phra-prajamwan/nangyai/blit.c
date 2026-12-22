#include <math.h>
#include <stdint.h>
// premultiplied BGRA sprite onto BGR frame; anchor (ax,ay) in sprite lands on (x,y)
void blit(uint8_t*d,int W,int H,const uint8_t*s,int w,int h,float x,float y,float ax,float ay,float sx,float sy,float r,float al,float add,float tb,float tg,float tr,int wrap){
 float c=cosf(r),n=sinf(r); float X0=1e9,X1=-1e9,Y0=1e9,Y1=-1e9;
 for(int k=0;k<4;k++){float u=((k&1)?w:0)-ax,v=((k&2)?h:0)-ay;u*=sx;v*=sy;float X=x+u*c-v*n,Y=y+u*n+v*c;X0=fminf(X0,X);X1=fmaxf(X1,X);Y0=fminf(Y0,Y);Y1=fmaxf(Y1,Y);}
 int x0=fmaxf(0,floorf(X0)),x1=fminf(W-1,ceilf(X1)),y0=fmaxf(0,floorf(Y0)),y1=fminf(H-1,ceilf(Y1)); if(wrap){x0=0;x1=W-1;}
 float T[4]={tb*al,tg*al,tr*al,al*(1-add)};
 for(int j=y0;j<=y1;j++)for(int i=x0;i<=x1;i++){
  float dx=i-x,dy=j-y,u=(dx*c+dy*n)/sx+ax-.5f,v=(-dx*n+dy*c)/sy+ay-.5f;
  if(wrap){u=fmodf(u,w);if(u<0)u+=w;}
  int a=(int)floorf(u),b=(int)floorf(v); if(b<-1||b>=h||(!wrap&&(a<-1||a>=w)))continue;
  float fu=u-a,fv=v-b,p[4]={0,0,0,0};
  for(int q=0;q<4;q++){int A=a+(q&1),B=b+(q>>1); if(wrap)A%=w; if(A<0||B<0||A>=w||B>=h)continue; float g=((q&1)?fu:1-fu)*((q>>1)?fv:1-fv); const uint8_t*z=s+4*(B*(long)w+A); p[0]+=g*z[0];p[1]+=g*z[1];p[2]+=g*z[2];p[3]+=g*z[3];}
  if(p[3]<.5f&&p[2]<.5f)continue; uint8_t*o=d+3*(j*(long)W+i); float ia=1-p[3]*T[3]/255;
  for(int k=0;k<3;k++){float t=o[k]*ia+p[k]*T[k]; o[k]=t>255?255:t;}
 }}
