// Draws the logo, banner and screenshots with the game's own art. Run: npm run pictures
const fs = require('fs'), path = require('path');
const { open, grown, DAY, noon, chromium, root } = require('./open.js');
const HOUR = 36e5, out = f => path.join(root, f);
const HIDE = '#panel,#top,#say{display:none!important}';

// The logo on an n by n pixel grid, moved in by o so Android can crop its edges.
const logo = (n, o) => `(()=>{requestAnimationFrame=()=>{};W=HH=${n};lay.width=lay.height=cv.width=cv.height=${n};S.place='home';glow=0;
  cx.fillStyle='#ee4b35';cx.fillRect(0,0,${n},${n});
  const c=32+${o};for(let y=-24;y<=24;y++)for(let x=-24;x<=24;x++)if(x*x+y*y<580){cx.fillStyle=(x-7)**2+(y+9)**2<230?'#ffe08a':'#ffc93d';cx.fillRect(c+x,c+y,1,1)}
  g.clearRect(0,0,${n},${n});g.save();g.translate(${o},${o});const P=BREED.wild,q=curve([[4,110,17],[12,76,13.5],[25,58,11],[24,47,8.5],[27,38,7]]);
  tube([[4,110,17],[12,76,13.5],[25,58,11],[24,47,8.5],[27,38,7]],P);spikes(q,P.h,8,27,4,5);
  dots(curve([[22,110,8],[25,76,7],[33,59,5.4],[30,47,4.2],[32,40,3]]),P.c);g.fillStyle=P.d;for(const[x,y]of[[26,73],[28,66],[29,60],[28,54],[27,48],[28,43]])g.fillRect(x,y,9,1);
  head(33,32,1.12,-.06,P,{eye:'open'},{...STAGE[3],horn:1.15});g.restore();stampLayer(P,'logo');return cv.toDataURL()})()`;

// Every kind at every age, one row an element.
const kinds = `(()=>{requestAnimationFrame=()=>{};const ks=Object.keys(KIND);W=ks.length*160+10;HH=5*150+16;for(const c of[cv,lay])c.width=W,c.height=HH;cx.imageSmoothingEnabled=false;S.place='home';
  const rows=[['wild',0],['chili',1],['fish',2],['berry',3],['meat',4]],bgc=['#f7d9b0','#f6b48f','#a8dbe8','#4b4688','#e0736a'];
  rows.forEach(([f,s],j)=>{const y0=j*150+(j?16:0);cx.fillStyle=bgc[j];cx.fillRect(0,y0,W,166);ks.forEach((k,i)=>{g.clearRect(0,0,W,HH);fxT=1.3;dragon(84+i*160,j*150+155,STAGE[s],{sleep:0,wing:.8,eye:'open',open:s===4?.7:0},look(f,'',k),1.3);stampLayer(look(f,'',k),f+k)})});
  const o=document.createElement('canvas');o.width=W*2;o.height=HH*2;const x=o.getContext('2d');x.imageSmoothingEnabled=false;x.drawImage(cv,0,0,W*2,HH*2);return o.toDataURL()})()`;

// Grown dragons and a hatchling along the ledge.
const family = (from, gap, size) => `(()=>{requestAnimationFrame=()=>{};scenery();cx.drawImage(bg,0,0);alive(6);
  const a=[['chili',2,'west'],['berry',2,'lung'],['meat',3,'hydra'],['fish',2,'feather'],['wild',0,'lung']];
  a.forEach(([f,s,k],i)=>{const P=look(f,'',k);const x=${from}+i*${gap}-(s?0:${gap}*.12),st={...STAGE[s],s:STAGE[s].s*${size}};shade(x-10,48*st.s);g.clearRect(0,0,W,HH);
    dragon(Math.round(W/2+10),GY+3,st,{sleep:0,wing:[.9,.72,.95,.78,.8][i],eye:i===4?'happy':'open',open:i===2?.5:0,tilt:[-.1,.05,-.2,.02,-.25][i]},P,i*1.3+.4);stampLayer(P,f+k,false,x)})})()`;

(async () => {
  const b = await chromium.launch();
  const png = async (g, n, o, sizes) => {
    const src = await g.run(logo(n, o));
    for (const [file, px] of sizes) {
      const url = await g.p.evaluate(async ([s, k]) => { const i = new Image(); i.src = s; await i.decode(); const c = document.createElement('canvas'); c.width = c.height = k; const x = c.getContext('2d'); x.imageSmoothingEnabled = false; x.drawImage(i, 0, 0, k, k); return c.toDataURL(); }, [src, px]);
      fs.writeFileSync(out(file), Buffer.from(url.split(',')[1], 'base64'));
    }
  };
  const icons = async () => {
    const g = await open(b, { save: grown });
    await png(g, 64, 0, [['icons/icon-1024.png', 1024], ['icons/icon-512.png', 512], ['icons/icon-192.png', 192], ['icons/apple-touch-icon.png', 192]]);
    const h = await open(b, { save: grown });
    await png(h, 80, 8, [['icons/maskable-480.png', 480]]);
    const k = await open(b, { save: grown });
    await png(k, 96, 16, [['icons/android-foreground.png', 480]]);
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
    phone('docs/beach.png', { form: 'fish', kind: 'feather', place: 'beach' }, noon),
    phone('docs/town.png', { form: 'chili', kind: 'lung', place: 'city' }, noon + 6 * HOUR),
    phone('docs/smash.png', { form: 'meat', kind: 'hydra', age: 15 * DAY }, noon + 9 * HOUR, async g => {
      await g.p.click('#a-play'); await g.p.click('#gRaze'); const [x, y] = await g.run('[(Q.ox+Q.w*.4)/W,(Q.oy+Q.h*.55)/HH]'), c = await g.p.locator('#c').boundingBox();
      await g.p.mouse.move(c.x + x * c.width, c.y + y * c.height); await g.p.mouse.down(); await g.wait(2300);
    })]);
  const g = await open(b, { save: grown });
  await g.run('requestAnimationFrame=()=>{};ro.disconnect()'); await g.wait(100);
  fs.writeFileSync(out('docs/kinds.png'), Buffer.from((await g.run(kinds)).split(',')[1], 'base64'));
  await b.close();
})();
