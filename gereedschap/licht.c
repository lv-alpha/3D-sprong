// Stap 2 van het licht: per punt van de lichtkaart stralen volgen (hemel, zon via weerkaatsing, lampen).
// Gebruik: licht <stralen per punt> <0 = met inrichting, 1 = zonder>. Uitvoer: werk/uit0.bin of uit1.bin.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <float.h>
typedef struct{float x,y,z;}V;
#define A(a,b) ((V){(a).x+(b).x,(a).y+(b).y,(a).z+(b).z})
#define S(a,b) ((V){(a).x-(b).x,(a).y-(b).y,(a).z-(b).z})
#define M(a,k) ((V){(a).x*(k),(a).y*(k),(a).z*(k)})
#define D(a,b) ((a).x*(b).x+(a).y*(b).y+(a).z*(b).z)
static V X(V a,V b){return(V){a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
static V U(V a){return M(a,1/sqrtf(D(a,a)));}
int T,C,L,W,H;V*P,*alb;int*occ;typedef struct{V n,u,w;float a0,a1,b0,b1;int W,H,X,Y,s,c;}Ch;Ch*ch;int*tl;typedef struct{float x,y,z,w,h;V e;}La;La*la;
typedef struct{V lo,hi;int l,n;}Nd;Nd*nd;int nn;int*ti;V*cen;typedef struct{V a,e,f,n;int id;}Tr;Tr*tr;
static int ax;static int cmp(const void*a,const void*b){float p=((float*)&cen[*(int*)a])[ax],q=((float*)&cen[*(int*)b])[ax];return p<q?-1:p>q;}
static void bld(int k,int s,int n){V lo={1e9,1e9,1e9},hi={-1e9,-1e9,-1e9};for(int i=s;i<s+n;i++)for(int j=0;j<3;j++){V p=P[ti[i]*3+j];lo.x=fminf(lo.x,p.x);lo.y=fminf(lo.y,p.y);lo.z=fminf(lo.z,p.z);hi.x=fmaxf(hi.x,p.x);hi.y=fmaxf(hi.y,p.y);hi.z=fmaxf(hi.z,p.z);}
 nd[k].lo=lo;nd[k].hi=hi;if(n<=3){nd[k].l=s;nd[k].n=n;return;}
 float best=1e30;int ba=0,bm=n/2;for(int a=0;a<3;a++){ax=a;qsort(ti+s,n,4,cmp);float*sa=malloc(4*n);V l={1e9,1e9,1e9},h={-1e9,-1e9,-1e9};
  #define G(i) for(int j=0;j<3;j++){V p=P[ti[i]*3+j];l.x=fminf(l.x,p.x);l.y=fminf(l.y,p.y);l.z=fminf(l.z,p.z);h.x=fmaxf(h.x,p.x);h.y=fmaxf(h.y,p.y);h.z=fmaxf(h.z,p.z);}
  #define AR ((h.x-l.x)*(h.y-l.y)+(h.y-l.y)*(h.z-l.z)+(h.z-l.z)*(h.x-l.x))
  for(int i=n-1;i>0;i--){G(s+i)sa[i]=AR;}l=(V){1e9,1e9,1e9};h=(V){-1e9,-1e9,-1e9};
  for(int i=0;i<n-1;i++){G(s+i)float c=AR*(i+1)+sa[i+1]*(n-1-i);if(c<best){best=c;ba=a;bm=i+1;}}free(sa);}
 ax=ba;qsort(ti+s,n,4,cmp);int l=nn;nn+=2;nd[k].l=l;nd[k].n=0;bld(l,s,bm);bld(l+1,s+bm,n-bm);}
static int hit(V o,V d,float mx,int any,float*tt){float best=mx;int id=-1;V iv={1/d.x,1/d.y,1/d.z};int st[96],sp=0;st[sp++]=0;
 while(sp){Nd*q=&nd[st[--sp]];float a=(q->lo.x-o.x)*iv.x,b=(q->hi.x-o.x)*iv.x,t0=fminf(a,b),t1=fmaxf(a,b);a=(q->lo.y-o.y)*iv.y;b=(q->hi.y-o.y)*iv.y;t0=fmaxf(t0,fminf(a,b));t1=fminf(t1,fmaxf(a,b));a=(q->lo.z-o.z)*iv.z;b=(q->hi.z-o.z)*iv.z;t0=fmaxf(t0,fminf(a,b));t1=fminf(t1,fmaxf(a,b));
  if(t1<fmaxf(t0,0)||t0>best)continue;
  if(q->n){for(int i=q->l;i<q->l+q->n;i++){Tr*r=&tr[i];V p=X(d,r->f);float de=D(r->e,p);if(fabsf(de)<1e-12f)continue;float in=1/de;V s=S(o,r->a);float u=D(s,p)*in;if(u<-1e-5f||u>1.00001f)continue;V qv=X(s,r->e);float v=D(d,qv)*in;if(v<-1e-5f||u+v>1.00001f)continue;float t=D(r->f,qv)*in;if(t>1e-5f&&t<best){best=t;id=i;if(any)return id;}}}
  else{V c0=nd[q->l].lo;(void)c0;int a1=q->l,b1=q->l+1;float m=D(S(nd[a1].lo,nd[b1].lo),d);if(m<0){st[sp++]=b1;st[sp++]=a1;}else{st[sp++]=a1;st[sp++]=b1;}}}
 *tt=best;return id;}
static inline float rf(unsigned*s){*s^=*s<<13;*s^=*s>>17;*s^=*s<<5;return(*s>>8)*(1.f/16777216);}
static V SUN={.4385f,-.6734f,.5951f};static V SE={9.6f,8.6f,7.2f};
static V sky(V d){if(d.z<0)return(V){.55f,.62f,.40f};float t=powf(1-d.z,3);return(V){.50f+.55f*t,.74f+.42f*t,1.15f+.10f*t};}
static V lamps(V p,V n,unsigned*s){float w[128],tot=0;for(int i=0;i<L;i++){V d=S(((V){la[i].x,la[i].y,la[i].z}),p);float r2=D(d,d);w[i]=0;if(d.z<=0||r2>400)continue;float r=sqrtf(r2);float c=fmaxf(D(d,n)/r+.12f,0)*(d.z/r);w[i]=c*la[i].w*la[i].h*la[i].e.x/(r2+.3f);tot+=w[i];}
 if(tot<=0)return(V){0,0,0};float q=rf(s)*tot;int i=0;while(i<L-1&&(q-=w[i])>0)i++;if(w[i]<=0)return(V){0,0,0};La*l=&la[i];V lp={l->x+(rf(s)-.5f)*l->w,l->y+(rf(s)-.5f)*l->h,l->z-.012f};V d=S(lp,p);float r2=D(d,d),r=sqrtf(r2);d=M(d,1/r);float c=D(d,n);if(c<=0||d.z<=0)return(V){0,0,0};float t;if(hit(p,d,r-.004f,1,&t)>=0)return(V){0,0,0};
 return M(l->e,c*d.z*l->w*l->h/r2*tot/w[i]);}
static V hemi(V n,unsigned*s,float u,float v){float r=sqrtf(u),a=6.2831853f*v;V t=fabsf(n.z)<.9f?U(X((V){0,0,1},n)):U(X((V){1,0,0},n)),b=X(n,t);return U(A(A(M(t,r*cosf(a)),M(b,r*sinf(a))),M(n,sqrtf(fmaxf(1e-4f,1-u)))));}
int main(int c,char**v){int spp=atoi(v[1]),leeg=atoi(v[2]);FILE*f=fopen("werk/in.bin","rb");int h[5];fread(h,4,5,f);T=h[0];C=h[1];L=h[2];W=h[3];H=h[4];P=malloc(T*36);alb=malloc(T*12);occ=malloc(T*4);fread(P,36,T,f);fread(alb,12,T,f);fread(occ,4,T,f);ch=malloc(C*sizeof(Ch));fread(ch,sizeof(Ch),C,f);{int k=0;for(int i=0;i<C;i++)k+=ch[i].c;tl=malloc(k*4);fread(tl,4,k,f);}la=malloc(L*32);fread(la,32,L,f);fclose(f);
 ti=malloc(T*4);cen=malloc(T*12);int n=0;for(int i=0;i<T;i++){cen[i]=M(A(A(P[i*3],P[i*3+1]),P[i*3+2]),1/3.f);if(occ[i]&&!(leeg&&occ[i]==2))ti[n++]=i;}nd=malloc(sizeof(Nd)*2*n+99);nn=1;bld(0,0,n);tr=malloc(n*sizeof(Tr));for(int i=0;i<n;i++){int t=ti[i];tr[i].a=P[t*3];tr[i].e=S(P[t*3+1],P[t*3]);tr[i].f=S(P[t*3+2],P[t*3]);V g=X(tr[i].e,tr[i].f);float q=D(g,g);tr[i].n=q>0?U(g):(V){0,0,1};tr[i].id=t;}
 SUN=U(SUN);float*O=calloc(W*H*7,4);
 #pragma omp parallel for schedule(dynamic,4)
 for(int k=0;k<C;k++){Ch*q=&ch[k];if(leeg&&occ[tl[q->s]]==2)continue;for(int y=0;y<q->H;y++)for(int x=0;x<q->W;x++){
  float a=q->a0+(q->a1-q->a0)*x/(q->W-1),b=q->b0+(q->b1-q->b0)*y/(q->H-1);float best=1e30,ba=0,bb=0;
  for(int i=0;i<q->c&&best>0;i++){V*p=&P[tl[q->s+i]*3];float g[3][2];for(int j=0;j<3;j++){g[j][0]=D(p[j],q->u);g[j][1]=D(p[j],q->w);}int in=1;float ar=(g[1][0]-g[0][0])*(g[2][1]-g[0][1])-(g[2][0]-g[0][0])*(g[1][1]-g[0][1]);if(fabsf(ar)<1e-9f)continue;
   for(int j=0;j<3;j++){float*r=g[j],*s=g[(j+1)%3];if(((s[0]-r[0])*(b-r[1])-(s[1]-r[1])*(a-r[0]))*ar<0)in=0;}
   if(in){best=0;ba=a;bb=b;break;}
   for(int j=0;j<3;j++){float*r=g[j],*s=g[(j+1)%3],ex=s[0]-r[0],ey=s[1]-r[1],m=((a-r[0])*ex+(b-r[1])*ey)/(ex*ex+ey*ey+1e-12f);m=fmaxf(0,fminf(1,m));float px=r[0]+m*ex,py=r[1]+m*ey,d=(px-a)*(px-a)+(py-b)*(py-b);if(d<best){best=d;float cx=(g[0][0]+g[1][0]+g[2][0])/3,cy=(g[0][1]+g[1][1]+g[2][1])/3,l=sqrtf((cx-px)*(cx-px)+(cy-py)*(cy-py))+1e-6f,z=fminf(.01f/l,.5f);ba=px+(cx-px)*z;bb=py+(cy-py)*z;}}}
  float sx=(q->a1-q->a0)/(q->W-1),sy=(q->b1-q->b0)/(q->H-1),sm=1.6f*fmaxf(sx,sy);if(best>sm*sm)continue;
  V*p0=&P[tl[q->s]*3];float dn=D(p0[0],q->n);V o=A(A(M(q->u,ba),M(q->w,bb)),M(q->n,dn+.008f));
  unsigned s=(k*7919u+y*104729u+x*1299709u)*2654435761u|1;for(int i=0;i<4;i++)rf(&s);
  float r0=rf(&s),r1=rf(&s);V sum={0,0,0},sl={0,0,0};int bad=0;
  for(int i=0;i<spp;i++){float u=fmodf((i+.5f)/spp+r0,1),vv=fmodf(i*.61803399f+r1,1);V n=q->n,pp=o,th={1,1,1};
   sl=A(sl,lamps(pp,n,&s));V d=hemi(n,&s,u,vv);
   for(int bo=0;bo<4;bo++){float t;int id=hit(pp,d,1e9,0,&t);if(id<0){V e=sky(d);sum=A(sum,((V){th.x*e.x*3.14159f,th.y*e.y*3.14159f,th.z*e.z*3.14159f}));break;}
    V gn=tr[id].n;if(D(gn,d)>0){if(bo==0)bad++;break;}V al=alb[tr[id].id];th=(V){th.x*al.x,th.y*al.y,th.z*al.z};pp=A(A(pp,M(d,t)),M(gn,.002f));n=gn;
    {V e=lamps(pp,n,&s);sl=A(sl,((V){th.x*e.x,th.y*e.y,th.z*e.z}));}V e={0,0,0};float cs=D(SUN,n);if(cs>0){float tt;if(hit(pp,SUN,1e9,1,&tt)<0)e=A(e,M(SE,cs));}
    sum=A(sum,((V){th.x*e.x,th.y*e.y,th.z*e.z}));if(bo==3)break;d=hemi(n,&s,rf(&s),rf(&s));}
   if(i==15&&bad>9){bad=spp;break;}}
  float*z=&O[((q->Y+y)*W+q->X+x)*7];z[0]=sum.x/spp;z[1]=sum.y/spp;z[2]=sum.z/spp;z[4]=sl.x/spp;z[5]=sl.y/spp;z[6]=sl.z/spp;z[3]=bad>spp*.3f?0:1;}}
 f=fopen(leeg?"werk/uit1.bin":"werk/uit0.bin","wb");fwrite(O,28,W*H,f);fclose(f);}
