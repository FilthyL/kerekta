<img src="icons/icon-192.png" width="96" alt="Pocket Dragon logo">

# Pocket Dragon

A virtual pet in the spirit of the Tamagotchi. Hatch a dragon, then feed, pet, wash, fly and travel with it as it grows in real time.

- `index.html` is the whole game: art, sound and logic. Open it in a browser to play.
- `manifest.webmanifest` and `sw.js` make it installable and playable offline once it is served over HTTPS, for example from GitHub Pages.
- `android/` wraps it as an Android app. Run `android/build.sh` with the Android build tools, `android.jar` and your keystore.

The dragon is saved in the browser or app it lives in.
