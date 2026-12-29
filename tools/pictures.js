// Draws the logo, banner and screenshots with the game's own art. Run: npm run pictures
const fs = require('fs'), path = require('path');
const { open, grown, DAY, noon, chromium, root } = require('./open.js');
const HOUR = 36e5, out = f => path.join(root, f);
const HIDE = '#panel,#top,#say{display:none!important}';

// The logo: the dragon looking straight at you. n is the pixel grid, o moves it in so Android can crop its edges.
const logo = (n, o) => `(()=>{requestAnimationFrame=()=>{};W=HH=${n};lay.width=lay.height=cv.width=cv.height=${n};S.place='home';glow=0;
  const K={o:'#160a1c',d:'#22142f',b:'#3d2a57',m:'#5c4585',l:'#8f78bd',h:'#f0b43c',H:'#a8641c',g:'#ffe08a',e:'#ffd21f',E:'#ff7a1a',w:'#ffffff',r:'#8c1230',R:'#d92b3a'},c=64+${o};
  for(let y=0;y<${n};y++)for(let x=0;x<${n};x++){const X=x+.5-c,Y=y+.5-c-2,r=Math.hypot(X,Y),a=Math.atan2(Y,X),ray=((a/6.2832*18+18.25)%1)<.5;cx.fillStyle=r<43?(r>40?'#ffe08a':ray?'#ff9a2e':'#ff8420'):ray?'#d3202f':'#b01428';cx.fillRect(x,y,1,1)}
  g.clearRect(0,0,${n},${n});
  const side=s=>{g.save();g.translate(c,${o}+8);g.scale(s*1.84,1.84);const P2=(a,k)=>poly(a,K[k]);
    dots(curve([[8,22,5],[16,18,4.8],[24,12,3.8],[27,4,2.2],[25,-2,.7]]),K.H);dots(curve([[8,21,4],[16,17,3.6],[24,11,2.8],[27,3.6,1.4],[25,-1.4,.4]]),K.h);dots(curve([[9,19.6,1.3],[16,15.4,1.2],[23.4,9.6,.9],[26,4,.4]]),K.g);
    g.strokeStyle=K.H;g.lineWidth=.8;[[13,15,15,22],[18,12,21,18.6],[22,8,26.5,13]].forEach(([a,b,d,e])=>{g.beginPath();g.moveTo(a,b);g.lineTo(d,e);g.stroke()});
    dots(curve([[14,29,3],[21,28,2.4],[27,23,1.5],[29.5,17,.5]]),K.H);dots(curve([[14,28.4,2],[21,27.4,1.6],[27,22.4,.8]]),K.h);
    [[[12,30],[29,31],[18,37]],[[13,35],[26,40],[15,42]],[[11,40],[20,48.5],[10,47]]].forEach(a=>P2(a,'d'));[[[13,31],[27,31.4],[18,34]],[[13,36],[24,39.6],[15,39.6]],[[11,41],[18,47],[11.5,44]]].forEach(a=>P2(a,'R'));
    P2([[0,13],[6,14.5],[12,19],[16.5,26],[15.5,35],[11.5,42],[9.5,50],[5.5,56],[0,58]],'b');
    P2([[16.5,26],[15.5,35],[11.5,42],[9.5,50],[5.5,56],[6,49],[7.6,42],[9,36],[13,32]],'d');
    P2([[0,13],[5,14.4],[7.5,18],[4,23],[2.4,29],[0,30]],'m');P2([[0,13],[2.6,13.8],[3,19],[0,24]],'l');
    P2([[8,18],[12,20],[15,24.4],[9,22.6]],'m');
    P2([[9,36],[13,33],[11,40],[8.6,44]],'m');P2([[10,36.4],[12.4,34.4],[11,38.4]],'l');
    P2([[0,29],[2.6,29],[3.2,37],[5.4,43.4],[4.6,48],[0,49.4]],'m');P2([[0,29],[1.4,29],[1.7,38],[2.8,44],[0,46]],'l');
    [31.4,34.4,37.4,40.4].forEach(y=>P2([[0,y],[2.7,y-.9],[2.8,y+.1],[0,y+1]],'b'));
    P2([[2.6,31.8],[15.6,24.6],[15,31.6],[8.4,35.4],[4,35]],'o');
    P2([[4.4,32.2],[14.2,27],[13,31.2],[8.2,33.8]],'E');P2([[5.6,32],[13.4,27.9],[12.2,30.8],[8.2,32.9]],'e');P2([[7,31.6],[11.6,29.2],[10.8,30.6],[8.2,31.9]],'w');P2([[8.9,28.8],[10.3,29.2],[9.5,33.2],[8.7,32.6]],'o');
    P2([[1,31.4],[4,25.4],[17.4,19.6],[18,24.4],[9.4,27.8],[4,31.6]],'m');P2([[3.4,27],[5,24.6],[17.4,19.6],[17.6,21.6],[8,25.4]],'l');P2([[1,31.4],[4,31.6],[9.4,27.8],[18,24.4],[17.9,23.4],[8.6,26.8],[3.4,30]],'d');
    P2([[1.9,45.6],[5,43.6],[5.2,46],[3.4,47.4]],'o');P2([[2.4,45.6],[4.4,44.4],[4.2,45.6]],'R');
    P2([[0,49],[4.6,48],[9.6,43.6],[9.6,49.6],[6.8,52],[0,51.6]],'d');P2([[0,49],[4.6,48],[9.6,43.6],[9.4,45.4],[5,49.4],[0,50.2]],'m');
    P2([[0,51.6],[7,51.6],[5.4,57],[0,60]],'r');P2([[0,55],[4.4,54.4],[6.6,52],[5.8,58],[2.6,61.4],[0,62.4]],'b');P2([[0,58.6],[3,57.6],[2,61],[0,62.4]],'m');
    P2([[5,50],[8.4,49],[7,57.4]],'w');P2([[1.6,51],[3.8,51],[2.8,54.6]],'w');P2([[3.4,56.6],[5,55.4],[4.6,52.8]],'w');P2([[7,53],[8.4,49],[7,57.4]],'l');
    P2([[3.4,15],[7.4,4.6],[8.6,17]],'H');P2([[4.4,14.6],[7.2,6.6],[7,15.6]],'h');g.restore()};
  side(1);side(-1);g.save();g.translate(c,${o}+8);g.scale(1.84,1.84);poly([[-3,15],[0,-1],[3,15]],K.H);poly([[-1.7,14.6],[0,2],[1.2,14.6]],K.h);poly([[0,19],[2.3,22.4],[0,27],[-2.3,22.4]],K.o);poly([[0,20],[1.5,22.4],[0,25.6],[-1.5,22.4]],K.R);poly([[0,20.4],[.8,22],[-.8,22]],K.w);g.restore();
  // hard pixels, one dark outline
  const im=g.getImageData(0,0,${n},${n}),d=im.data,a=new Uint8Array(${n}*${n}),pal=Object.values(K).map(RGB);
  for(let q=0;q<a.length;q++){const i=q*4;if(d[i+3]<128){d[i+3]=0;continue}a[q]=1;d[i+3]=255;let m=1e9,b;for(const p of pal){const e=(p[0]-d[i])**2+(p[1]-d[i+1])**2+(p[2]-d[i+2])**2;if(e<m){m=e;b=p}}d[i]=b[0];d[i+1]=b[1];d[i+2]=b[2]}
  const out=(a,t)=>{const z=a.slice();for(let q=0;q<a.length;q++)if(!a[q]){const x=q%${n};if(x&&a[q-1]||x<${n}-1&&a[q+1]||a[q-${n}]||a[q+${n}]){const i=q*4;d[i]=22;d[i+1]=10;d[i+2]=28;d[i+3]=255;z[q]=1}}return z};out(out(a));
  g.putImageData(im,0,0);cx.drawImage(lay,0,0);return cv.toDataURL()})()`;

// Every kind and its five forms.
const kinds = `(()=>{requestAnimationFrame=()=>{};const ks=Object.keys(KIND);W=5*184;HH=ks.length*158;for(const c of[cv,lay])c.width=W,c.height=HH;cx.imageSmoothingEnabled=false;S.place='home';
  const bgc=['#f7d9b0','#a8dbe8','#4b4688','#f0a58e'],el=['chili','fish','berry','meat','chili','berry','fish','chili'];
  ks.forEach((k,j)=>{cx.fillStyle=bgc[j%4];cx.fillRect(0,j*158,W,158);for(let i=0;i<5;i++){const P=look(i?el[j]:'wild','',k);g.clearRect(0,0,W,HH);fxT=1.3;rank=[0,0,4,8,14][i];dragon(98+i*182,j*158+150,{...STAGE[i],s:STAGE[i].s*.93},{sleep:0,wing:.85,eye:i<2?'round':'open',open:i===4?.8:0},P,1.3);stampLayer(P,'e'+k+i)}});
  const o=document.createElement('canvas');o.width=W*2;o.height=HH*2;const x=o.getContext('2d');x.imageSmoothingEnabled=false;x.drawImage(cv,0,0,W*2,HH*2);return o.toDataURL()})()`;

// Grown dragons and a hatchling along the ledge.
const family = (from, gap, size) => `(()=>{requestAnimationFrame=()=>{};scenery();cx.drawImage(bg,0,0);alive(6);
  const a=[['chili',3,'west'],['berry',3,'lung'],['meat',3,'hydra'],['fish',3,'feather'],['wild',0,'west']];
  a.forEach(([f,s,k],i)=>{const P=look(f,'',k);const x=${from}+i*${gap}-(s?0:${gap}*.12),st={...STAGE[s],s:STAGE[s].s*${size}};shade(x-10,48*st.s);g.clearRect(0,0,W,HH);
    dragon(Math.round(W/2+10),GY+3,st,{sleep:0,wing:[.9,.72,.95,.78,.8][i],eye:i===4?'round':'open',open:i===2?.5:0,tilt:[-.1,.05,-.2,.02,-.25][i]},P,i*1.3+.4);stampLayer(P,f+k,false,x)})})()`;

(async () => {
  const b = await chromium.launch();
  const png = async (g, n, o, sizes) => {
    const src = await g.run(logo(n, o));
    for (const [file, px] of sizes) {
      const url = await g.p.evaluate(async ([s, k]) => { const i = new Image(); i.src = s; await i.decode(); const c = document.createElement('canvas'); c.width = c.height = k; const x = c.getContext('2d'); x.imageSmoothingEnabled = k % i.width !== 0; x.imageSmoothingQuality = 'high'; x.drawImage(i, 0, 0, k, k); return c.toDataURL(); }, [src, px]);
      fs.writeFileSync(out(file), Buffer.from(url.split(',')[1], 'base64'));
    }
  };
  const icons = async () => {
    const g = await open(b, { save: grown });
    await png(g, 128, 0, [['icons/icon-1024.png', 1024], ['icons/icon-512.png', 512], ['icons/icon-192.png', 192], ['icons/apple-touch-icon.png', 192]]);
    const h = await open(b, { save: grown });
    await png(h, 160, 16, [['icons/maskable-480.png', 480]]);
    const k = await open(b, { save: grown });
    await png(k, 192, 32, [['icons/android-foreground.png', 576]]);
  };
  const wide = async (file, width, height, dpr, left, top, size, from, gap, big) => {
    const g = await open(b, { save: { ...grown, place: 'home' }, at: noon + 6 * HOUR, viewport: { width, height }, deviceScaleFactor: dpr });
    await g.p.addStyleTag({ content: HIDE + `#ttl{position:absolute;left:${left}px;top:${top}px;color:#fff;font:700 ${size}px/.92 "Pixelify Sans";text-shadow:0 6px #7f1722,6px 0 #2a0b22,-6px 0 #2a0b22,0 -6px #2a0b22,0 12px #2a0b22,6px 6px #2a0b22,-6px 6px #2a0b22}#ttl span{display:block;color:#ffc93d}#ttl small{display:block;font:800 ${Math.round(size * .26)}px/1.35 Nunito;margin-top:28px;text-shadow:0 3px #2a0b22,3px 0 #2a0b22,-3px 0 #2a0b22,0 -3px #2a0b22}` });
    await g.p.evaluate(() => { const d = document.createElement('div'); d.id = 'ttl'; d.innerHTML = 'Pocket<span>Dragon</span><small>Raise it. Pet it.<br>Fly it to the moon.</small>'; document.querySelector('#stage').append(d); });
    await g.wait(300); await g.p.waitForTimeout(300);
    await g.run('requestAnimationFrame=()=>{};ro.disconnect();size()'); await g.wait(100); // stop the game before drawing over it
    await g.run(family(from, gap, big));
    await g.p.screenshot({ path: out(file) });
  };
  const phone = async (file, save, at, act) => {
    const g = await open(b, { save: { ...grown, ...save }, at, viewport: { width: 390, height: 780 }, deviceScaleFactor: 2 });
    await g.p.addStyleTag({ content: 'dialog{animation:none!important}' });
    await g.wait(12500); if (act) await act(g);
    if (!act) await g.p.mouse.move(195, 1); await g.p.screenshot({ path: out(file) });
  };
  const loot = { coin: 1, crown: 1, ruby: 1, sword: 1, star: 1, skull: 1 };
  await Promise.all([icons(),
    wide('docs/banner.png', 1600, 520, 1, 70, 120, 120, 'W*.4', 'W*.125', .84),
    wide('icons/social.png', 1280, 640, 1, 60, 60, 118, 'W*.46', 'W*.112', .66)]);
  await Promise.all([
    phone('docs/home.png', { hoard: loot }, noon - 5 * HOUR),
    phone('docs/beach.png', { form: 'fish', kind: 'feather', place: 'beach', age: 31 * DAY, seen: 4, lvl: 12 }, noon),
    phone('docs/town.png', { form: 'chili', kind: 'lung', place: 'city', age: 15 * DAY, lvl: 9 }, noon + 6 * HOUR),
    phone('docs/closeup.png', { form: 'chili', kind: 'drake', age: 31 * DAY, seen: 4, lvl: 9 }, noon + 6 * HOUR, async g => { await g.run('unleash()'); await g.p.waitForTimeout(500); await g.run('ult.cut=.6'); await g.wait(40); }),
    phone('docs/smash.png', { form: 'meat', kind: 'hydra', age: 15 * DAY }, noon + 9 * HOUR, async g => {
      await g.p.click('#a-play'); await g.p.click('#gRaze'); const [x, y] = await g.run('[(Q.ox+Q.w*.4)/W,(Q.oy+Q.h*.55)/HH]'), c = await g.p.locator('#c').boundingBox();
      await g.p.mouse.move(c.x + x * c.width, c.y + y * c.height); await g.p.mouse.down(); await g.wait(2300);
    })]);
  const g = await open(b, { save: grown });
  await g.run('requestAnimationFrame=()=>{};ro.disconnect()'); await g.wait(100);
  fs.writeFileSync(out('docs/kinds.png'), Buffer.from((await g.run(kinds)).split(',')[1], 'base64'));
  await b.close();
})();
