from leaderboard.config import APP_ICON_PATH
from leaderboard.ui import build_app


app = build_app()


if __name__ == "__main__":
    # Host comes from GRADIO_SERVER_NAME (default 127.0.0.1); the Dockerfile sets it to 0.0.0.0.
    app.launch(server_port=7860, favicon_path=str(APP_ICON_PATH))
