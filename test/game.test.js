const { describe, test: solo, before, after } = require('node:test'), assert = require('node:assert/strict');
const { open, grown, DAY, noon, chromium } = require('../tools/open.js');
let browser;
const jobs = Math.max(2, require('node:os').availableParallelism());
before(async () => { browser = await chromium.launch(); });
after(() => browser.close());
const HOUR = 36e5, all = [], test = (name, fn) => all.push([name, fn]);
const it = (name, opts, fn) => test(name, async () => {
  const g = await open(browser, opts);
  await fn(g);
  assert.deepEqual(g.errors, [], 'no script errors');
  await g.p.context().close();
});
const landed = g => g.wait(7000);

it('an egg hatches, takes a name and is there next time', {}, async g => {
  await g.wait(1000);
  assert.equal(await g.p.locator('#eggs button').count(), 8);
  await g.p.click('#eggs [data-k=lung]'); await g.wait(500);
  for (let i = 0; i < 14; i++) await g.p.mouse.click(195, 480);
  await g.wait(6500);
  await g.p.fill('#nm', 'Vex'); await g.p.click('#namer .go');
  await g.p.reload(); await g.wait(500);
  assert.equal(await g.p.textContent('#name'), 'Vex');
  assert.match(await g.p.textContent('#sub'), /Gate koi, day\s1/);
});
it('it is flying when you open the app, then lands and greets you', { save: { ...grown, last: noon - 9 * HOUR } }, async g => {
  await g.wait(500);
  assert.equal(await g.run('!!roam'), true);
  await landed(g);
  assert.equal(await g.run('!!roam'), false);
  assert.match(await g.says(), /spotted you|saw you/);
});
it('a button pressed while it is flying is done after it lands', { save: { ...grown, clean: 20 } }, async g => {
  await g.wait(500); await g.p.click('#a-wash'); await g.wait(4000);
  assert.ok(await g.run('S.clean') > 99);
});
it('it takes off again when ignored', { save: grown }, async g => {
  await landed(g); await g.wait(85000);
  assert.equal(await g.run('!!roam'), true);
});
it('stroking it makes it happier', { save: { ...grown, joy: 40 } }, async g => {
  await landed(g);
  await g.p.mouse.move(150, 440); await g.p.mouse.down();
  for (let i = 0; i < 10; i++) await g.p.mouse.move(150 + (i % 2) * 90, 440, { steps: 4 });
  await g.p.mouse.up();
  assert.ok(await g.run('S.joy') > 50);
});
it('feeding fills it up and counts towards the breed', { save: { ...grown, food: 40 } }, async g => {
  await landed(g); await g.p.click('#a-feed'); await g.p.click('#foods button:nth-child(2)');
  assert.ok(await g.run('S.food') > 63); assert.equal(await g.run('S.diet.fish'), 1);
});
for (const [food, breed] of [['meat', 'Obsidian'], ['fish', 'Tide'], ['chili', 'Ember'], ['berry', 'Moon']])
  it(`${food} raises the ${breed} breed`, { save: { ...grown, form: 'wild', seen: 0, age: DAY - 1000, diet: { meat: 1, fish: 1, chili: 1, berry: 1, [food]: 3 } } }, async g => {
    await landed(g);
    assert.match(await g.p.textContent('#sub'), new RegExp(`${breed} skyfang`));
    assert.match(await g.says(), /happening/); await g.wait(4500); assert.match(await g.says(), new RegExp(`${breed} skyfang`));
  });
it('it visits every place and finds something at each', { save: grown }, async g => {
  await landed(g);
  for (const place of ['beach', 'woods', 'frost', 'city', 'moon']) {
    await g.p.click('#a-go'); await g.p.click(`#places [data-k=${place}]`); await g.wait(3500);
    assert.equal(await g.run('S.place'), place);
    await g.run('patAt(glint(),GY+12)'); await g.wait(5000);
    assert.equal(await g.run(`S.did['dig-${place}']`), 1, place);
  }
});
it('the moon waits for a full-grown dragon', { save: { ...grown, age: 2 * DAY } }, async g => {
  await landed(g); await g.p.click('#a-go');
  assert.equal(await g.p.isDisabled('#places [data-k=moon]'), true);
});
it('Sky dash is winnable and pays out in joy', { save: { ...grown, joy: 30 } }, async g => {
  await landed(g); await g.p.click('#a-play'); await g.p.click('#gFly');
  for (let i = 0; i < 1500; i++) {
    await g.wait(17);
    if (await g.run(`(()=>{if(!G||G.over)return true;const n=G.rocks.find(r=>r.x-G.x-W*.28>-16),y=n?(n.a+n.b)/2+12:90;if(G.y>y&&G.v>-20)patAt(9,9)})()`)) break;
  }
  assert.ok(await g.run('G?G.t:0') > 20, 'a careful player lasts 20 seconds');
  await g.wait(9000); assert.equal(await g.run('!!G'), false); assert.ok(await g.run('S.joy') > 45);
});
for (const form of ['chili', 'fish', 'berry', 'meat'])
  it(`${form} breath wrecks things`, { save: { ...grown, form, joy: 30 } }, async g => {
    await landed(g); await g.p.click('#a-play'); await g.p.click('#gRaze'); await g.wait(300);
    assert.equal(await g.run('Q.pct'), 0, 'it stands on its own');
    const box = await g.p.locator('#c').boundingBox(), at = async (x, y) => g.p.mouse.move(...await g.run(`[(Q.ox+Q.w*${x})/W,(Q.oy+Q.h*${y})/HH]`).then(([a, b]) => [box.x + a * box.width, box.y + b * box.height]));
    await at(.1, .9); await g.p.mouse.down();
    for (let i = 0; i < 60 && await g.run('!!Q'); i++) { await at(.1 + (i % 9) * .1, .92 - (i % 4) * .2); await g.wait(400); }
    await g.p.mouse.up(); await g.wait(3000);
    assert.equal(await g.run('!!Q'), false); assert.ok(await g.run('S.burnt') >= 40, `wrecked ${await g.run('S.burnt')}%`);
    assert.ok(await g.run('S.joy') > 40); assert.equal(await g.run('S.did.raze'), 1);
  });
for (const kind of ['west', 'lung', 'wyvern', 'hydra', 'drake', 'lind', 'sea', 'feather'])
  it(`a ${kind} lives a whole life`, { save: { ...grown, kind, form: 'wild', seen: 0, age: 1000 } }, async g => {
    await landed(g);
    for (const [form, age] of [['fish', 1], ['meat', 4], ['berry', 14], ['chili', 30]]) {
      await g.run(`S.form='${form}';S.age=${age}*DAY+9;S.asleep=false;S.energy=90;ui()`); await g.wait(3000); await g.run('ult=null;evo=null'); await g.wait(200);
      await g.p.click('#a-fire'); assert.equal(await g.run('!!ult'), true); await g.wait(7900); assert.equal(await g.run('!!ult'), false); await g.run("play('eat',1,'fish')"); await g.wait(1100);
      await g.run('S.asleep=true'); await g.wait(1200); await g.run('S.asleep=false');
    }
    assert.match(await g.p.textContent('#sub'), /^Ember /);
    await g.p.click('#bHoard'); assert.equal(await g.p.locator('#book canvas').count(), 8);
  });
it('dragons saved before there were kinds are still there', { save: { ...grown, kind: 3, bold: 0, hoard: { coin: 2 } } }, async g => {
  await landed(g); assert.match(await g.p.textContent('#sub'), /^Ember stormwing, day\s6/); assert.equal(await g.run('S.hoard.coin'), 2);
  assert.deepEqual(await g.run('[S.kind,S.soft]'), ['west', 3]);
});
it('idle tricks stop the moment you need it', { save: { ...grown, food: 40 } }, async g => {
  await landed(g); await g.run('unleash(true)'); await g.wait(400); await g.p.click('#a-feed'); assert.equal(await g.p.isVisible('#foods'), true);
});
it('the big moves stay off when motion is turned down', { save: grown, reducedMotion: 'reduce' }, async g => {
  await landed(g); await g.p.click('#a-fire'); await g.wait(500); assert.equal(await g.run('!!ult||quake>0'), false);
});
it('the evolution line shows what is still to come', { save: grown }, async g => {
  await landed(g); await g.p.click('#who'); assert.equal(await g.p.locator('#line canvas').count(), 5); assert.equal(await g.p.locator('#line .none').count(), 2);
});
it('care builds a bond that speeds up growing', { save: { ...grown, kind: 'lung', form: 'wild', seen: 0, age: 1000, food: 20 } }, async g => {
  await landed(g); const left = await g.run('STAGE[1].at-S.age-bonus()');
  await g.run('bond(700)'); await g.wait(1500);
  assert.ok(await g.run('level()') >= 8); assert.ok(await g.run('STAGE[1].at-S.age-bonus()') < left - 24 * HOUR);
  await g.wait(9000); assert.match(await g.p.textContent('#sub'), /jiao/);
});
it('a new bond level says so', { save: { ...grown, xp: 25 } }, async g => {
  await landed(g); await g.wait(5000); await g.run('bond(10)'); await g.wait(1300); assert.match(await g.says(), /Bond level 2/);
});
for (const kind of ['west', 'lung', 'wyvern', 'hydra', 'drake', 'lind', 'sea', 'feather'])
  it(`a soulbound ${kind} awakens`, { save: { ...grown, kind, lvl: 20, age: 31 * DAY, seen: 4, diet: { meat: 5, fish: 9, chili: 20, berry: 1 } } }, async g => {
    await landed(g); await g.p.click('#a-fire'); await g.wait(7900); assert.equal(await g.run('!!ult'), false); assert.ok(await g.run('awake') > 30);
  });
it('every kind has its own loves, gift, voice, forms and move', { save: grown }, async g => {
  const odd = await g.run(`Object.keys(KIND).filter(k=>!SOUL[k]||!FOODS[SOUL[k].food]||!PLACE[SOUL[k].place]||FORMS[k].length!==5||!MOVE[k]||!SKULL[k])`);
  assert.deepEqual(odd, []);
  for (const x of ['SOUL[k].gift', 'SOUL[k].is', 'SOUL[k].cry.join()', 'MOVE[k]']) assert.equal(await g.run(`new Set(Object.keys(KIND).map(k=>${x})).size`), 8, x);
});
it('every form of every kind has its painting', { save: grown }, async g => {
  assert.deepEqual(await g.run(`Object.keys(KIND).flatMap(k=>FORMS[k].flatMap((_,i)=>['','z','f',...(i?['h']:[])].map(s=>k+i+s))).filter(id=>!cel(id,look('chili','','west')))`), []);
});
it('Left or right plays five rounds', { save: grown }, async g => {
  await landed(g); await g.p.click('#a-play'); await g.p.click('#gGuess');
  for (let i = 0; i < 5; i++) { assert.match(await g.says(), new RegExp(`Round ${i + 1}`)); await g.p.click('#q0'); await g.wait(1500); }
  assert.match(await g.says(), /of 5/);
});
it('moments shape its nature and nothing else', { save: { ...grown, kind: 'lung' } }, async g => {
  await landed(g); for (const q of ['#q1', '#q0', '#q0', '#q0', '#q0']) { await g.run('moment()'); await g.p.click(q); await g.wait(200); }
  assert.deepEqual(await g.run('[S.bold,S.soft,S.kind,nature()]'), [1, 4, 'lung', 'Gentle']);
});
it('granting all three wishes brings one treasure', { save: grown }, async g => {
  await landed(g); await g.run('for(const w of wishes())did(w.k,w.n)'); await g.run("did('pat',50)");
  assert.equal(await g.run('Object.keys(S.hoard).length'), 1);
});
it('a day away leaves it hungry, not harmed', { save: { ...grown, last: noon - DAY } }, async g => {
  await g.wait(500);
  assert.ok(await g.run('S.food') < 30); assert.equal(await g.run('S.sick||S.stone'), false);
});
it('four days away turns it to stone, and it can come back', { save: { ...grown, last: noon - 4 * DAY } }, async g => {
  await g.wait(500); assert.match(await g.says(), /stone/);
  await g.p.click('#cure'); await g.wait(500);
  assert.equal(await g.run('S.stone'), false); assert.equal(await g.p.textContent('#name'), 'Vex');
});
it('medicine cures it', { save: { ...grown, sick: true, health: 40 } }, async g => {
  await g.wait(500); await g.p.click('#cure');
  assert.equal(await g.run('S.sick'), false); assert.ok(await g.run('S.health') > 80);
});
it('it sleeps at night and can be woken', { save: grown, at: noon + 11 * HOUR }, async g => {
  await g.run('S.woke=0'); await g.wait(9000); assert.equal(await g.run('S.asleep'), true);
  await g.p.click('#a-sleep'); assert.equal(await g.run('S.asleep'), false);
});
it('an elder passes on its wings and hoard', { save: { ...grown, age: 15 * DAY, form: 'meat', name: '<b>Vex', hoard: { coin: 1 } } }, async g => {
  await landed(g); await g.p.click('#who'); await g.p.click('#bPass'); await g.wait(1200);
  assert.equal(await g.run('S.hatched'), false); assert.equal(await g.run('S.wing'), 'meat');
  assert.equal(await g.run('S.hoard.coin'), 1); assert.equal(await g.run('S.family[0].name'), '<b>Vex');
  assert.equal(await g.run("S.book['west-meat']"), 1);
  await g.p.click('#eggs [data-k=hydra]'); await g.wait(300);
  await g.p.click('#who'); assert.equal(await g.p.textContent('#fam b'), '<b>Vex');
});
it('a newborn has no nature yet', { save: { ...grown, kind: 'lung', form: 'wild', seen: 0, age: 1000 } }, async g => {
  await landed(g); await g.p.click('#who'); assert.match(await g.p.textContent('#facts'), /Still forming/);
});
test('the account save follows you to a second device', async () => {
  const cloud = {}, a = await open(browser, { save: grown, cloud });
  await landed(a); await a.run('S.hoard.crown=1;acted()'); await a.wait(3000);
  const b = await open(browser, { cloud }); await b.wait(1000);
  assert.equal(await b.p.textContent('#name'), 'Vex'); assert.equal(await b.run('S.hoard.crown'), 1);
  assert.deepEqual([...a.errors, ...b.errors], []);
});
for (const [width, height] of [[320, 568], [360, 640], [430, 932], [844, 390], [1280, 800]])
  it(`everything fits at ${width} by ${height}`, { save: { ...grown, age: 15 * DAY, name: 'Wwwwwwwwwwwwww' }, viewport: { width, height } }, async g => {
    await g.wait(500);
    const out = await g.p.evaluate(() => [...document.querySelectorAll('#top button,#acts button,#bars>div,#say')].filter(e => { const r = e.getBoundingClientRect(); return r.left < -1 || r.top < -1 || r.right > innerWidth + 1 || r.bottom > innerHeight + 1 || e.scrollWidth > e.clientWidth + 1; }).map(e => e.id + e.textContent));
    assert.deepEqual(out, []);
  });
describe('Pocket Dragon', { concurrency: jobs }, () => { for (const [name, fn] of all) solo(name, fn); });
