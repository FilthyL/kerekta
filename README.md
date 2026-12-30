<p align="center"><img src="icons/icon-192.png" alt="The Pocket Dragon logo: a dragon staring straight at you" width="112"></p>

<p align="center">
  <img src="docs/banner.png" alt="Pocket Dragon. Raise it. Pet it. Fly it to the moon." width="100%">
</p>

<h3 align="center">
  <a href="https://github.com/FilthyL/kerekta/releases/download/android/pocket-dragon.apk">Get it on Android</a> &nbsp;·&nbsp;
  <a href="https://filthyl.github.io/kerekta/">Play in your browser</a>
</h3>

**Pocket Dragon is a little dragon that needs you.** Hatch it, feed it, pet it, and it grows up in real time, a bit every day. When you open the app it's already up in the sky. Then it sees you and comes down.

<p align="center">
  <img src="docs/home.png" alt="An Ember dragon at home at dawn" width="24%">
  <img src="docs/beach.png" alt="A Tide feathered serpent at the beach" width="24%">
  <img src="docs/town.png" alt="An Ember lung over the old town at dusk" width="24%">
  <img src="docs/smash.png" alt="An elder Obsidian hydra wrecking a fortress with lava" width="24%">
</p>

## What you get

**Eight kinds of dragon.** Choose an egg: the classic dragon, the Chinese lung, the wyvern, the hydra, the drake, the lindworm, the sea serpent or the feathered serpent.

**Four elements.** What you feed it while it's small makes it Ember, Tide, Moon or Obsidian. That's 32 dragons to raise, and a book to keep them in.

**Real evolutions.** Every kind has five forms of its own. The baby lung is a koi that leaps the Dragon Gate. The drake grows a crystal mountain on its back, and then the mountain wakes up. The wyvern ends with three tails and a swallowed sun behind it.

**Someone, not something.** Each kind has its own temper, voice, habits, favourite food and place, and a gift no other dragon has.

<p align="center"><img src="docs/kinds.png" alt="All eight kinds and their five forms" width="100%"></p>

**Signature moves.** Every kind has one, and every element answers with a disaster of its own: pillars of fire, a tidal wave, a starfall blizzard or a rain of meteors.

<p align="center"><img src="docs/closeup.png" alt="A close-up of an Ember drake as its move, Mountain stomp, begins" width="32%"></p>

**A bond that only grows.** Twenty levels, each earned with care. The closer you are, the faster it evolves.

**A dragon that knows you're there.** It watches your finger, leans into being stroked, and flies off for a while if you ignore it.

**Six places to go.** The beach, the woods, the frost peak, the old town, and the moon once it's full-grown. The sky follows your own clock, and something is hidden at every stop, every day.

**Three games.** Wreck a castle, a pirate ship or a stone golem with its breath: fire spreads, water blasts, frost shatters and lava explodes. Or dash through the rocks for gems, or guess which way it will look.

**A nature of its own.** Little moments come up and you choose what to do. Your choices make it bold, gentle or cheeky.

**A hoard and a family.** Grant its three daily wishes and it brings home treasure. One day an elder can leave you an egg that inherits its wings.

**It never dies.** Leave it for days and it turns to stone. Come back and you can wake it.

## Getting it

**On an Android phone:** [download Pocket Dragon](https://github.com/FilthyL/kerekta/releases/download/android/pocket-dragon.apk) and open the file. Your phone will ask if it's okay to install it.

**On anything else:** [open it in your browser](https://filthyl.github.io/kerekta/) and add it to your home screen. It works without internet too.

Your dragon lives on the phone or browser where you hatched it. There's no account and no ads, and deleting the app deletes the dragon.

## For developers

The game is one file, `index.html`, in plain HTML, CSS and JavaScript. No framework and no build step. The places, effects and sound are made by code. The dragons are painted sprites in `art.js`; [design/sprites](design/sprites) shows how they are made.

```sh
npm run serve      # http://localhost:8080
npm install && npx playwright install chromium
npm test           # plays the game in a real browser
npm run pictures   # redraws the banner and screenshots
npm run logo       # sculpts and renders the logo in Blender
```

| To change | Look for, in `index.html` |
| --- | --- |
| Kinds of dragon and eggs | `KIND` |
| Their forms and characters | `FORMS`, `SOUL` |
| Signature moves and disasters | `MOVE`, `ulting`, `disaster` |
| Bond levels and rewards | `PERKS` |
| Foods, elements and their colours | `FOODS`, `BREED` |
| How fast it grows and gets hungry | `STAGE`, `step` |
| Places and what's hidden there | `PLACE`, `scene`, `alive` |
| The little choices | `MOMENTS` |
| How the dragon is drawn | `western`, `serpent`, `quad`, `wyvern`, `head` |
| The logo | `tools/blender/head.py` (its own file) |
| The smash game | `build`, `strike`, `sieging` |

`android/` holds the Android wrapper and `test/device.sh` the emulator check. Every push runs the tests, builds the app and hatches a dragon on an emulator. A push to `main` also publishes the website and the APK.

The key in `tools/pocket-dragon.keystore` is public on purpose. It only gives every build the same signature so updates install over each other. Get the APK from this repo's releases and nowhere else.

[![Website](https://github.com/FilthyL/kerekta/actions/workflows/pages.yml/badge.svg)](https://github.com/FilthyL/kerekta/actions/workflows/pages.yml) [![Android app](https://github.com/FilthyL/kerekta/actions/workflows/android.yml/badge.svg)](https://github.com/FilthyL/kerekta/actions/workflows/android.yml)

## Credits

The dragons, places, logo and sounds were made for Pocket Dragon with the help of Claude, an AI. The dragons were painted with Stable Diffusion XL 1.0 and turned into pixel art. The lettering is [Pixelify Sans](https://github.com/eifetx/Pixelify-Sans) and [Nunito](https://github.com/googlefonts/nunito), both under the [Open Font License](fonts/OFL.txt).
