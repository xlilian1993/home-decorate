function render(houses,W,H,az=-.34,el=.98,cap=.88,zoom=1,view=null){
 const bytes=new Uint8ClampedArray(W*H*4), depth=new Float32Array(W*H).fill(-1e6);
 const sh=512, shadow=new Float32Array(sh*sh).fill(-1e6), scale=Math.min(W/(view?.width ?? 15.6),H/(view?.height ?? 13.8))*zoom, sx=Math.sin(az),cx=Math.cos(az),se=Math.sin(el),ce=Math.cos(el);
 const camera=(worldX,worldY,z)=>{
   const x=worldX-(view?.x ?? 0), y=worldY-(view?.y ?? 0);
   return [W/2+(x*cx+y*sx)*scale,H/2-((-x*sx+y*cx-.22)*se+(z-.38)*ce)*scale,(x*sx-y*cx)*ce+z*se];
 };
 const sun=(x,y,z)=>[sh/2+(x+.48*z)*30,sh/2+(y-.32*z)*30,z];
 function triangle(a,b,c,fn,w,h){
  const area=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]);if(Math.abs(area)<1e-8)return;
  const x0=Math.max(0,Math.floor(Math.min(a[0],b[0],c[0]))),x1=Math.min(w-1,Math.ceil(Math.max(a[0],b[0],c[0]))),y0=Math.max(0,Math.floor(Math.min(a[1],b[1],c[1]))),y1=Math.min(h-1,Math.ceil(Math.max(a[1],b[1],c[1])));
  for(let y=y0;y<=y1;y++)for(let x=x0;x<=x1;x++){
    let u=((x+.5-a[0])*(c[1]-a[1])-(y+.5-a[1])*(c[0]-a[0]))/area,
    v=((b[0]-a[0])*(y+.5-a[1])-(b[1]-a[1])*(x+.5-a[0]))/area;
    if(u>=-.00001&&v>=-.00001&&u+v<=1.00001)fn(y*w+x,u,v,1-u-v);
  }
 }
 const faces=[];
 function face(ps,col,k){
   const points=ps.map(p=>[camera(...p),sun(...p)]);
   for(let i=1;i<ps.length-1;i++){
    const [a,b,c]=[points[0],points[i],points[i+1]],sa=a[1],sb=b[1],sc=c[1];
    triangle(sa,sb,sc,(j,u,v,w)=>{const z=sa[2]*w+sb[2]*u+sc[2]*v;if(z>shadow[j])shadow[j]=z},sh,sh);
    faces.push([a,b,c,col,k]);
   }
 }
 for(const [room,n,p,b,top,hex,cut] of houses){
    const sectioned = cut && (!view || room === '墙体与洞口' || n === '垂地帘');
    const t=sectioned?Math.min(top,cap):top;if(b>=t)continue;
    const c=[0,2,4].map(i=>parseInt(hex.slice(i,i+2),16));
    const lo=p.map(([x,y])=>[x,y,b]),hi=p.map(([x,y])=>[x,y,t]);
    face(hi,cut&&top>cap&&n==='墙体'?[156,146,128]:c,1.055);
    for(let i=0;i<p.length;i++){let j=(i+1)%p.length,dx=p[j][0]-p[i][0],dy=p[j][1]-p[i][1],l=Math.hypot(dx,dy);
     face([lo[i],lo[j],hi[j],hi[i]],c,.82+.12*(-dy*.75-dx*.45)/l);}
 }
 const extent=100,ground=[[-extent,-extent,-.19],[extent,-extent,-.19],[extent,extent,-.19],[-extent,extent,-.19]];
 // Ground receives shadows but does not cast onto the model.
 const gp=ground.map(p=>[camera(...p),sun(...p)]);
 for(let j=1;j<=2;j++)faces.unshift([gp[0],gp[j],gp[j+1],[244,241,234],1]);
 for(const [a,b,c,col,k] of faces){
    const [ac,as]=a,[bc,bs]=b,[cc,cs]=c;
    triangle(ac,bc,cc,(j,u,v,w)=>{
     const z=ac[2]*w+bc[2]*u+cc[2]*v;if(z<depth[j]-.00001)return;depth[j]=z;
     const x=Math.floor(as[0]*w+bs[0]*u+cs[0]*v),y=Math.floor(as[1]*w+bs[1]*u+cs[1]*v),zz=as[2]*w+bs[2]*u+cs[2]*v;
     let oc=0;if(x>1&&x<sh-2&&y>1&&y<sh-2){for(const offset of [-sh-1,-sh+1,0,sh-1,sh+1])if(shadow[y*sh+x+offset]>zz+.068)oc++;}
     const f=k*(1-.032*oc);let idx=j*4;for(let i=0;i<3;i++)bytes[idx+i]=col[i]*f;bytes[idx+3]=255;
    },W,H);
 }
 return bytes;
}
