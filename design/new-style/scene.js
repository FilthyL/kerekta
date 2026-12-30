const INK={k:'#2a0b22',w:'#ffffff',r:'#ee4b35',R:'#9c1f2e',o:'#ff8a34',y:'#ffd84f',Y:'#c98a1c',g:'#56b04a',G:'#2b6b3a',b:'#4aa3e0',B:'#22548f',p:'#ff9db5',P:'#7d4aa8',s:'#d3dbe6',S:'#7f8aa0',n:'#8a4b2c',c:'#8ff0ea'};
const ART={"meat": "....kkkk../..kkrrrrk./.krrrpprrk/.krrpwprrk/krrrpprrrk/krrrrrrrk./kRrrrrRk../.kRRRRkk../..kkkkwwk./......kkwk", "play": "k......kkk/kk...kkrrk/krk.krrrrk/krrkrrrrk./krrrrrrk../.kRrrrrrk./.kRRrrrRk./..kRRRRk../...kkkk.../..........", "fire": "....k...../...krk..../...krrk.k./..krrrkkrk/.krrorrrrk/.kroyorrrk/krooyyorrk/krroyyyork/.krrowyok./..kkkkkk..", "moon": "...kkkk.../..kyyyk.../.kyyyk..../kyyyk...../kyyyk...../kyyyk...kk/kyyyykkkyk/.kyyyyyyk./..kYYYYk../...kkkk...", "wash": ".......kk./..kk..kcck/.kcck.kcck/.kcck..kk./..kk.kkk../....kbbbk./...kbwbbbk/...kbbbbBk/....kbbBk./.....kkk..", "heart": ".kk.kk./krrkrrk/krwrrrk/krrrrrk/.krrrk./..krk../...k..."};
function scene(x,W,H,P,t){const G=H-72,R=(a,b,w,h,c)=>{x.fillStyle=c;x.fillRect(Math.round(a),Math.round(b),Math.round(w),Math.round(h))},disc=(X,Y,r,c)=>{for(let j=-r;j<=r;j++){const w=Math.round(Math.sqrt(r*r-j*j));R(X-w,Y+j,w*2,1,c)}},h=i=>{const q=Math.sin(i*91.7)*4375.5;return q-Math.floor(q)};
  ['#3b2a63','#5b3476','#8a3f7f','#c2537a','#ee7a6a','#ffab69','#ffd487'].forEach((c,i,a)=>{const y=[0,26,48,66,82,96,110][i];R(0,y,W,H,c);if(i)for(let k=0;k<W;k+=2)R(k+((i%2)?1:0),y-1,1,1,c)});
  disc(W*.68,96,19,'#fff0b8');disc(W*.68,96,16,'#fffbe0');
  const cloud=(X,Y,c,d)=>{[[0,0,9],[9,-3,7],[-10,1,6],[18,1,5]].forEach(([a,b,r])=>{for(let j=-r;j<=2;j++){const w=Math.sqrt(r*r-j*j);R(X+a-w,Y+b+j,w*2,1,j>-1?d:c)}})};cloud(28,58,'#ffb09a','#d9707f');cloud(104,40,'#d9707f','#a34a7f');
  const range=(b,p,c,l)=>{for(let k=0;k<W;k++){let top=0,lit=0;for(const[cx,ht,w]of p){const d=Math.abs(k-cx),v=ht*(1-d/w);if(v>top){top=v;lit=k<cx&&(d/w)<.75}}top=Math.round(top/2)*2;R(k,b-top,1,top+90,lit?l:c)}};
  range(G,[[22,62,40],[66,48,34],[128,70,46]],'#8f4478','#b3587d');range(G+2,[[-4,40,34],[46,34,30],[94,42,34],[140,32,30]],'#5d2f66','#74396d');
  for(let k=-1;k<14;k++){const X=k*11+h(k)*5,ht=15+h(k+9)*11;for(let j=0;j<ht;j++){const w=(j%6)/6*3+j*.22+.6;R(X-w,G-ht+j+3,w*2,1,'#38214f')}}
  // ledge: grass lip over stone blocks
  R(0,G,W,H,'#4a2b52');R(0,G,W,5,'#d98a4e');R(0,G+3,W,3,'#a8573f');for(let k=0;k<W;k+=1){const d=h(k*3)*4|0;R(k,G+5,1,d,'#a8573f')}for(let k=0;k<W;k+=5+(h(k)*5|0))R(k,G-2,1,2,'#ffc06b');
  for(let k=0;k<9;k++){const X=h(k+3)*W,Y=G+10+h(k)*8;R(X,Y,5,2,'#6b3f66')}
  const d=dragon(P,{t});for(let j=0;j<2;j++)R(24+j*4,G+1+j,78-j*8,1,'#8a4238');
  d.px.forEach((q,i)=>{if(q)R((W-112)/2-2+i%112,G-103+(i/112|0),1,1,q)})
  // console
  const U=H-50;R(0,U,W,60,'#2b0f2e');R(0,U,W,2,'#ffb03a');R(0,U+2,W,1,'#b8542e');
  const box=(X,Y,w,q,c,l,d)=>{R(X+1,Y,w-2,q,'#160618');R(X,Y+1,w,q-2,'#160618');R(X+1,Y+1,w-2,q-2,c);R(X+2,Y+1,w-4,1,l);R(X+1,Y+q-3,w-2,2,d)};
  ['#ff8a2e','#ff7a9a','#ffd24a','#6fd6e8'].forEach((c,i)=>{const X=5+i*31;R(X,U+7,28,5,'#160618');R(X+1,U+8,[20,24,15,22][i],3,c);R(X+1,U+8,[20,24,15,22][i],1,'#ffffff66')});
  ['meat','heart','play','wash','fire','moon'].forEach((k,i)=>{const X=4+i*21;box(X,U+17,19,22,'#f3dcc0','#fff6e2','#cf9a78');const r=ART[k].split('/').filter(a=>a!=='..'),w=Math.max(...r.map(a=>a.length));r.forEach((q,j)=>[...q].forEach((c,n)=>{if(INK[c])R(X+((19-w)>>1)+n,U+17+((19-r.length)>>1)+j,1,1,INK[c])}))});
  box(4,5,54,17,'#4a2450','#7a4478','#331638');R(8,16,46,3,'#160618');R(8,16,29,3,'#ffd24a');
}
