// Opens the game in a browser for the tests and pictures, with a fixed clock and a saved dragon.
const fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const root = path.join(__dirname, '..'), URL_ = 'http://dragon.test/';
const DAY = 864e5, noon = new Date(2027, 0, 5, 12).getTime();
// The game keeps its state private, so hand the harness a way in.
const page = () => fs.readFileSync(path.join(root, 'index.html'), 'utf8')
  .replace(':ult||evo||roam||trip?.028:.04)', () => process.env.QUICK ? ':.09)' : ':ult||evo||roam||trip?.028:.04)') // fewer frames when nobody is looking
  .replace('\nconnect();', '\nwindow.game={run:c=>eval(c)};\nconnect();');
const grown = { id: 'x', name: 'Vex', hatched: true, warm: 14, food: 80, joy: 80, energy: 80, clean: 90, health: 100, seen: 3, age: 5 * DAY, form: 'chili', mute: true };

async function open(browser, { save, at = noon, cloud, ...view } = {}) {
  const ctx = await browser.newContext({ viewport: { width: 390, height: 760 }, ...view }), p = await ctx.newPage(), errors = [];
  p.on('pageerror', e => errors.push(e.stack));
  await p.route(URL_ + '**', r => {
    const f = new URL(r.request().url()).pathname;
    return f === '/' ? r.fulfill({ contentType: 'text/html', body: page() }) : r.fulfill({ path: path.join(root, f) });
  });
  if (cloud) {
    await p.exposeFunction('_set', v => { cloud.saved = v; });
    await p.exposeFunction('_get', () => cloud.saved);
    await p.addInitScript(() => { window.claude = { use: async n => n === 'user' ? { id: async () => 'me' } : { doc: () => ({ set: v => _set(v), onSnapshot: async cb => { const v = await _get(); cb({ exists: !!v, metadata: { fromCache: false }, data: () => Object.freeze(v) }); } }) } }; });
  }
  await p.clock.install({ time: at });
  if (save) await p.addInitScript(v => { localStorage['pocket-dragon-1'] ??= v; }, JSON.stringify({ last: at, woke: at, moment: at, ...save }));
  await p.goto(URL_);
  await p.evaluate(() => Promise.all(['600 16px Nunito', '800 16px Nunito', '700 16px "Pixelify Sans"'].map(f => document.fonts.load(f))));
  return { p, errors, wait: ms => p.clock.runFor(ms), run: code => p.evaluate(c => game.run(c), code), says: () => p.textContent('#msg') };
}
module.exports = { open, grown, DAY, noon, chromium, root };
