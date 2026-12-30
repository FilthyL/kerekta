const EMBER={ink:'#2b0f2e',skin:['#3d0f33','#6e1539','#ab1f3f','#d93a45','#ff7a5c'],belly:['#8a4a4a','#cf8a5e','#f3c283','#ffe6b0'],horn:['#2a1838','#4a3355','#7d6480','#d9c3b0'],bone:['#3d0f33','#5a1238','#861a3c','#b02a42'],wing:['#2a1136','#43163f','#e0632f','#ffa23f'],claw:['#9a6b6a','#fff3d6'],fire:['#e8432e','#ff8a2e','#ffd24a','#fff6c4'],eye:'#ffd83d',eyeD:'#ff9a1f'};
function dragon(P,o={}){
  const W=112,H=112,s=Sculpt(W,H),t=o.t||0,b=Math.sin(t*6.283),X=56,G=104, hx=X+13+(o.hx||0),hy=G-62+b*.9+(o.hy||0),wy=b*1.6;
  const wing=(ox,oy,k,d,far)=>{const w=[ox-13*k,oy-27*k-wy],T=[[ox-43*k,oy-37*k-wy*2.2],[ox-47*k,oy-15*k-wy*1.6],[ox-36*k,oy+3*k-wy],[ox-20*k,oy+9*k]],e=[ox-3,oy+8*k],m=far?'wing':'wing',A=far?0:2,B=far?1:1;
    const mid=(a,c,q)=>{const x=(a[0]+c[0])/2,y=(a[1]+c[1])/2;return[x+(w[0]-x)*q,y+(w[1]-y)*q]},pts=[...T,e],out=[[ox,oy],w,T[0]];for(let i=1;i<pts.length;i++){const m1=mid(pts[i-1],pts[i],.26);out.push([(pts[i-1][0]+m1[0]*2)/3,(pts[i-1][1]+m1[1]*2)/3],m1,[(pts[i][0]+m1[0]*2)/3,(pts[i][1]+m1[1]*2)/3],pts[i])}
    s.flat(out,d,m,far?1:2);if(!far)pts.slice(0,-1).forEach((a,i)=>{const c=pts[i+1];s.flat([w,[w[0]+(a[0]-w[0])*.96,w[1]+(a[1]-w[1])*.96],mid(a,c,.30)],d+.1,m,3)});
    T.forEach(a=>s.limb([[...w,d+.6,1.7*k],[(w[0]+a[0])/2,(w[1]+a[1])/2-2*k,d+.6,1.4*k],[...a,d+.6,.8]],'bone',14));s.limb([[ox,oy,d+2,4*k],[ox-4*k,oy-14*k-wy*.5,d+2,3.2*k],[...w,d+2,2.6*k]],'bone');s.limb([[...w,d+3,1.8*k],[w[0]+2,w[1]-5*k,d+3,.7]],'horn',5)};
  wing(X-3,G-45,.86,-30,true);
  // tail sweeps round to the front
  const tl=s.limb([[X-14,G-13,-8,9],[X-31,G-7,-6,6.6],[X-44,G-10,-5,4.8],[X-49,G-22,-4,3.4],[X-43+b,G-31,-4,2.2]],'skin');
  const f=tl.at(-1);s.flat([[f[0]-3,f[1]+3],[f[0]-6,f[1]-5],[f[0]+1,f[1]-14],[f[0]+7,f[1]-4],[f[0]+3,f[1]+2]],-2,'horn',2);s.flat([[f[0]+1,f[1]+2],[f[0]+1,f[1]-14],[f[0]+7,f[1]-4],[f[0]+3,f[1]+2]],-1.9,'horn',1);
  const lick=(x,y,k,a,p)=>{const w=Math.sin(t*6.283*2+p)*1.3*k;[[1,0],[.72,1],[.44,2]].forEach(([q,c])=>{const z=k*q,cs=Math.cos(a),sn=Math.sin(a),R=(u,v)=>[x+u*cs-v*sn,y+u*sn+v*cs];s.flat([R(0,-5*z),R(7*z,-6*z+w*.3),R(17*z,-1.5*z+w),R(9*z,1*z+w*.4),R(12*z,5*z+w*.7),R(4*z,6*z),R(-2*z,3*z)],17+c*.1,'fire',c)})};
  // far legs
  s.limb([[X+10,G-30,-9,6],[X+15,G-15,-9,4.6],[X+17,G-5,-8,4.4],[X+20,G-3.5,-7,3.6]],'skin');
  // body: one big shape, chest forward
  s.limb([[X-13,G-16,0,14],[X-5,G-26,1,14.5],[X+3,G-36,2,13]],'skin');
  s.limb([[X+3,G-40,3,10.5],[X+8,G-50,4,8.6],[hx-4,hy+6,5,8]],'skin');
  s.limb([[X+5,G-13,6,7],[X+10,G-24,8,8],[X+13,G-36,8,7.4],[X+13,G-47,8,5.6]],'belly');
  // haunch, legs, paws
  s.limb([[X-15,G-14,9,12],[X-12,G-12,10,11]],'skin');s.limb([[X-13,G-4.5,15,4.8],[X-4,G-3.6,16,4.2]],'skin');
  s.limb([[X+1,G-32,13,7],[X+4,G-18,14,5.2],[X+4,G-6,15,4.8],[X+8,G-3.8,16,4]],'skin');
  [[X-1,G-3],[X+2,G-2.6],[X+11,G-3],[X+8,G-2.4]].forEach(([a,c])=>s.stamp(a,c,['ww','ww'],{w:P.claw[1]}));
  // spine
  [[X-2,G-53,1.0,3.5,0],[X-6,G-45,.9,3.3,1.7]].forEach(q=>lick(...q));
  wing(X-5,G-41,1,18,false);
  // head: a third of the dragon, wedge shaped, heavy brow
  const jaw=o.open||0;
  lick(hx-8,hy+4,1.12,3.25,2.2);
  s.limb([[hx+1,hy-11,14,3.4],[hx-5,hy-20,13,3],[hx-13,hy-26,12,2.1],[hx-17,hy-35,12,.8]],'horn');
  s.limb([[hx-1,hy+8+jaw,22,6],[hx+10,hy+10+jaw*2,23,4.6],[hx+17,hy+9+jaw*2.6,23,3]],'belly');
  if(jaw>1)s.flat([[hx+3,hy+5],[hx+20,hy+6],[hx+17,hy+7+jaw*2],[hx+4,hy+8+jaw]],24,'ink',0);
  s.limb([[hx-3,hy-1,24,11.4],[hx+2,hy,26,10.6]],'skin');
  s.limb([[hx+5,hy+1,27,8.6],[hx+14,hy+3,28,6.8],[hx+21,hy+4,28,5]],'skin');
  s.limb([[hx-3,hy-8,31,3.2],[hx+5,hy-7.6,34,4],[hx+13,hy-3.4,35,3],[hx+17,hy-.5,33,2]],'skin');
  s.limb([[hx+16,hy-3,31,1.6],[hx+18,hy-7,31,.7]],'horn',6);
  s.limb([[hx-5,hy-8,30,4.2],[hx-15,hy-13,30,3.8],[hx-25,hy-15,29,2.8],[hx-34,hy-23,29,.8]],'horn');
  const E={k:P.ink,y:P.eye,o:P.eyeD,w:'#ffffff'};
  s.stamp(hx+2,hy-5,o.blink?['.........','kkkk.....','.kkkkkkk.','...kkkk..']:['kkkk......','kyykkkkk..','.kywykkkk.','.koykyykk.','..kooookk.','...kkkkk..'],E);
  s.stamp(hx+22,hy+1,['kk','.k'],E);
  s.stamp(hx+3,hy+8,['kk..............','.kkkk........kkk','....kkkkkkkkkk..'],{k:P.skin[0]});
  s.stamp(hx+17,hy+9,['ww','ww','w.'],{w:'#fff3d6'});s.stamp(hx+10,hy+11,['ww','w.'],{w:'#fff3d6'});
  return{W,H,px:s.bake({...P,ink:[P.ink]},P.ink)}}
if(typeof module!=='undefined')module.exports={dragon,EMBER};
