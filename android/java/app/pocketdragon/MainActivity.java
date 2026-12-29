package app.pocketdragon;

import android.app.Activity;
import android.os.Bundle;
import android.webkit.WebSettings;
import android.webkit.WebView;

/** Shows the game, which ships inside the app and runs without a network. */
public class MainActivity extends Activity {
  private WebView web;

  @Override
  protected void onCreate(Bundle state) {
    super.onCreate(state);
    web = new WebView(this);
    web.setBackgroundColor(0xffee4b35);
    WebSettings s = web.getSettings();
    s.setJavaScriptEnabled(true);
    s.setDomStorageEnabled(true); // the dragon is saved in localStorage
    s.setTextZoom(100);
    setContentView(web);
    web.loadUrl("file:///android_asset/index.html");
  }

  @Override
  protected void onPause() {
    super.onPause();
    web.onPause();
  }

  @Override
  protected void onResume() {
    super.onResume();
    web.onResume();
  }

  @Override
  public void onBackPressed() {
    web.evaluateJavascript("(()=>{const d=document.querySelector('dialog[open]');d&&d.close();return !!d})()",
        closed -> { if (!"true".equals(closed)) moveTaskToBack(true); });
  }
}
