import os
import sys
import webbrowser
from pathlib import Path
from threading import Timer


def find_app_root():
    if getattr(sys, "frozen", False):
        return Path(sys._MEIPASS)
    return Path(__file__).resolve().parents[1]


def main():
    app_root = find_app_root()
    app_dir = app_root / "frontend" / "demo_light"
    app_script = app_dir / "storm.py"

    os.chdir(app_dir)
    sys.argv = [
        "streamlit",
        "run",
        str(app_script),
        "--server.headless=true",
        "--server.address=127.0.0.1",
        "--server.port=8501",
        "--browser.gatherUsageStats=false",
    ]

    Timer(2.0, lambda: webbrowser.open("http://127.0.0.1:8501")).start()

    from streamlit.web import cli

    cli.main()


if __name__ == "__main__":
    main()
