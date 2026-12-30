const fs=require('fs'),{chromium}=require('playwright');const P=JSON.parse(fs.readFileSync(__dirname+'/paths.json'))[0].out.map(o=>/z\s*$/i.test(o.D)?o.D:o.D+'z');
const k=1/1.445,sc=s=>s.replace(/-?\d+(\.\d+)?/g,n=>(n*k).toFixed(1)); // I read positions off the big picture
const art=(C,id)=>{const f=(d,c,x='')=>`<path d="${d}" fill="${c}" ${x}/>`,F=(d,c,x)=>f(sc(d),c,x),ln=(d,w,c=C.ink)=>`<path d="${sc(d)}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const head=P[1];return `
<defs><clipPath id="h${id}"><path d="${head}"/></clipPath><clipPath id="e${id}"><path d="${P[2]}"/></clipPath><clipPath id="n${id}">${[3,4,5,6,7,8].map(i=>`<path d="${P[i]}"/>`).join('')}</clipPath><clipPath id="o${id}"><path d="${P[0]}"/></clipPath></defs>
${F('M296 120L322 200L420 176L404 134Z',C.ink)}<g stroke="${C.ink}" stroke-width="17" stroke-linejoin="round">${P.filter((_,i)=>i!==2).map(d=>f(d,C.ink)).join('')}${F('M399 407Q470 380 537 417L679 467L636 519L503 482Z',C.ink)}</g>
${F('M150 480L345 520L530 720L640 860L40 860L70 700Z',C.ink)}${F('M78 706L131 706L150 860L62 860Z',C.d)}${F('M157 706L346 706L440 800L460 860L190 860Z',C.belly)}${F('M245 706L346 706L440 800L460 860L300 860Z',C.bellyD)}${F('M387 706L508 706L640 860L520 860Z',C.b)}${F('M440 706L508 706L640 860L580 860Z',C.d)}${ln('M160 722Q260 744 372 716',13)}
${F('M399 407Q440 385 500 390L545 418L690 440L640 525L590 532L500 486Q430 455 399 407Z',C.mouth)}${F('M430 440Q500 430 560 462Q600 478 628 512L590 520L505 478Q455 462 430 440Z',C.tongue)}
<g clip-path="url(#n${id})">${f(P[4],C.d)}${f(P[6],C.b)}${[3,5,7,8].map(i=>f(P[i],C.belly)).join('')}
 ${F('M335 530L380 520L520 720L450 720Q370 640 320 560Z',C.d)}${F('M215 440L330 440L360 720L245 720Q215 600 235 520Z',C.bellyD)}</g>
<g clip-path="url(#o${id})">${f(P[0],C.horn)}${F('M273 30Q290 110 394 142L322 155Q300 90 273 30Z',C.hornD)}</g>
<g clip-path="url(#h${id})">
 ${f(head,C.b)}
 ${/* mane burns out toward the tips */''}
 ${F('M0 0L250 150Q200 215 262 262Q180 300 268 345Q215 385 285 420L200 560L0 560Z',C.m1)}
 ${F('M0 0L190 128Q150 200 190 243Q130 262 178 302Q120 330 218 360Q170 420 130 450L0 520Z',C.m2)}
 ${F('M0 0L118 95Q100 160 128 190L95 235Q90 262 118 275L88 345L112 372L95 452L0 520Z',C.m3)}
 ${F('M43 39Q90 160 190 243L262 262Q150 190 120 90Z',C.m1)}${F('M27 207Q90 280 178 302L268 330Q160 270 110 228Z',C.m1)}${F('M27 358Q130 385 218 360L275 385Q150 400 27 358Z',C.b)}
 ${/* the cel shadow: one hard shape under brow, cheek and jaw */''}
 ${F('M262 555L281 424Q300 372 352 356Q408 346 396 405Q425 452 498 440L505 484L545 505L592 532L640 520L630 600L570 700L520 580L366 455Z',C.d)}
 ${F('M285 420Q300 340 372 322Q470 312 530 372Q580 404 700 380L716 470L660 420L617 406L571 395L537 417Q470 380 399 407Q360 350 300 440Z',C.d)}
 ${F('M322 187Q300 230 330 262Q352 292 398 300Q376 262 428 221Q400 205 322 187Z',C.d)}
 ${/* light from above */''}
 ${F('M322 187Q400 150 440 182Q520 238 600 300Q560 292 500 256Q430 204 322 187Z',C.l)}${F('M668 300Q700 330 700 385Q688 420 672 432Q690 360 655 318Z',C.l)}
 ${F('M372 470Q440 545 520 580Q560 625 572 672Q540 610 506 588Q420 550 372 470Z',C.b)}
 ${F('M440 186Q500 222 560 272Q500 246 446 204Z','#ffffff','opacity=".85"')}
 ${/* horn on the nose and spur on the chin */''}
 ${F('M600 318Q650 300 690 312L760 300L700 160Q660 170 660 200Q655 270 600 318Z',C.horn)}${F('M668 190Q690 250 664 306L725 310L712 240Z',C.hornD)}
 ${F('M520 578Q560 600 584 597L600 700L560 700Z',C.hornD)}${F('M520 578Q548 610 570 685L560 640Q545 600 584 597Z',C.horn)}
 </g>
 ${F('M560 405L650 405L650 450L575 446Z',C.mouth)}
 ${/* teeth */''}
 ${[['M566 388Q594 384 620 398L593 440Z'],['M614 398Q640 400 664 412L633 450Z'],['M657 412Q680 416 704 404Q700 446 679 467Z'],['M466 450Q482 452 498 439L505 484Q484 474 466 450Z'],['M500 484Q528 482 547 467L545 508Q520 502 500 484Z'],['M540 508Q568 506 586 490L593 532Q560 528 540 508Z'],['M588 532Q616 530 636 519Q634 548 622 562Q602 552 588 532Z']].map(([d])=>`<path d="${sc(d)}" fill="${C.tooth}" stroke="${C.ink}" stroke-width="4" stroke-linejoin="round"/>`).join('')}
 ${F('M620 402L633 450L640 408Z',C.toothD)}${F('M574 392L593 440L598 392Z',C.toothD)}${F('M668 414L679 467L684 416Z',C.toothD)}
 ${/* eye */''}
 <g clip-path="url(#e${id})">${f(P[2],C.eye)}${F('M400 250L520 300L460 310L396 280Z',C.eyeD)}<ellipse cx="${(452*k).toFixed(1)}" cy="${(268*k).toFixed(1)}" rx="16" ry="19" fill="${C.iris}"/><ellipse cx="${(454*k).toFixed(1)}" cy="${(268*k).toFixed(1)}" rx="4.6" ry="19" fill="${C.ink}"/><circle cx="${(441*k).toFixed(1)}" cy="${(259*k).toFixed(1)}" r="4.4" fill="#fff"/></g>
 <path d="${P[2]}" fill="none" stroke="${C.ink}" stroke-width="6" stroke-linejoin="round"/>
 ${F('M330 196Q400 196 440 224Q500 268 552 306Q500 296 462 266Q420 232 398 262Q400 226 330 196Z',C.ink)}
 ${F('M392 292Q440 322 520 310Q450 342 392 292Z',C.ink)}
 ${/* face lines */''}
 ${F('M690 352Q668 338 650 352Q664 350 672 366Q684 366 690 352Z',C.ink)}${F('M640 330Q610 338 590 324Q612 350 644 338Z',C.ink)}${F('M399 407Q352 372 330 318Q340 392 392 420Z',C.ink)}
 ${ln('M548 330Q566 346 590 348',4)}${ln('M520 344Q540 362 566 364',4)}${ln('M300 262Q312 284 334 296',4)}${ln('M282 292Q292 314 314 326',4)}`};
const COL={
 crimson:{ink:'#1d0a24',b:'#e0263c',d:'#8f1239',l:'#ff6a55',m1:'#ff5a2a',m2:'#ff9a1f',m3:'#ffd94a',horn:'#f4e4c4',hornD:'#a98a86',belly:'#ffd58a',bellyD:'#d08a4e',mouth:'#4a0a24',tongue:'#ff5a6e',tooth:'#ffffff',toothD:'#c9d2ea',eye:'#ffe14a',eyeD:'#ffa62b',iris:'#ff7a1a'},
 azure:{ink:'#0b1030',b:'#1f7ff0',d:'#1b3fa8',l:'#6fd0ff',m1:'#22b5f5',m2:'#5fe6f5',m3:'#e2ffff',horn:'#f4f0ff',hornD:'#8f97cf',belly:'#e6f6ff',bellyD:'#93b8ea',mouth:'#1a0f4a',tongue:'#ff6a9a',tooth:'#ffffff',toothD:'#b9c8f0',eye:'#fff07a',eyeD:'#ffc23a',iris:'#ff8a2a'},
 night:{ink:'#0a0614',b:'#3a2a66',d:'#1c1238',l:'#7a62c8',m1:'#a020c0',m2:'#ff2f7a',m3:'#ffb0c8',horn:'#ffd76a',hornD:'#a8662a',belly:'#6a5aa8',bellyD:'#3c2f70',mouth:'#2a0420',tongue:'#ff3a6a',tooth:'#ffffff',toothD:'#c0b8e8',eye:'#ff4a5a',eyeD:'#c0143c',iris:'#ffd0d8'}};
const bg=(a,b,c)=>`<rect width="512" height="512" fill="${a}"/><g transform="translate(300 250)">${[...Array(22)].map((_,i)=>{const t=i/22*6.283,w=.055+(i%3)*.022;return`<path d="M0 0L${600*Math.cos(t-w)} ${600*Math.sin(t-w)}L${600*Math.cos(t+w)} ${600*Math.sin(t+w)}Z" fill="${b}"/>`}).join('')}</g><circle cx="300" cy="250" r="168" fill="${c}"/>`;
const svg=(n,B,id)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">${bg(...B)}<g transform="translate(1 6) scale(.99)">${art(COL[n],id)}</g></svg>`;
module.exports={svg,COL};
if(require.main===module)(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1500,height:800}});const A=svg('crimson',['#ffb01f','#ffc94a','#fff0b0'],'a'),B=svg('azure',['#0d2a80','#143a9c','#ff9a3a'],'b'),D=svg('night',['#ff2f5a','#ff5a78','#ffd9c0'],'c');
await p.setContent(`<body style="margin:0;background:#fff;display:flex;gap:12px"><div style="width:780px;height:780px">${A}</div><div><div style="width:380px;height:380px">${B}</div><div style="width:380px;height:380px;margin-top:12px">${D}</div></div><div>${[180,96,48].map(z=>`<div style="width:${z}px;height:${z}px;border-radius:22%;overflow:hidden;margin-bottom:12px">${A}</div>`).join('')}</div></body>`);await p.screenshot({path:'anime.png'});await b.close()})()
