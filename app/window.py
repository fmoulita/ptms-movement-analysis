import webview
from pathlib import Path
from app.api import PTMSApi


class PTMSLauncher:
    def __init__(self):
        self.ui_path = Path(__file__).parent.parent / "ui" / "index.html"
        self.api = PTMSApi()

    def run(self):
        webview.create_window(
            title="PTMS Vessel Movement Analysis",
            url=self.ui_path.as_uri(),
            js_api=self.api,
            width=900,
            height=600,
            resizable=True
        )
        webview.start(debug=True)


def start_app():
    """Entry point untuk aplikasi"""
    app = PTMSLauncher()
    app.run()