import os
from kivy.app import App
from kivy.uix.label import Label

try:
    from jnius import autoclass
    from android.runnable import run_on_ui_thread
    ANDROID = True
except Exception:
    ANDROID = False

if ANDROID:
    WebView = autoclass("android.webkit.WebView")
    WebViewClient = autoclass("android.webkit.WebViewClient")
    PythonActivity = autoclass("org.kivy.android.PythonActivity")

    @run_on_ui_thread
    def open_web(path):
        act = PythonActivity.mActivity
        wv = WebView(act)
        s = wv.getSettings()
        s.setJavaScriptEnabled(True)
        s.setDomStorageEnabled(True)
        s.setAllowFileAccess(True)
        s.setMediaPlaybackRequiresUserGesture(False)
        wv.setWebViewClient(WebViewClient())
        act.setContentView(wv)
        wv.loadUrl("file://" + path)


class MedApp(App):
    def build(self):
        if ANDROID:
            open_web(os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html"))
        return Label(text="Daily Medicine Reminder")

    def on_pause(self):
        return True


MedApp().run()
