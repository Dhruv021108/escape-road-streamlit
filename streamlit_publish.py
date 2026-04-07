import functools
import pathlib
import socket
import threading
import http.server
import socketserver

import streamlit as st
from streamlit.components.v1 import iframe

BASE_DIR = pathlib.Path(__file__).resolve().parent
HTML_PATH = BASE_DIR / "index.html"

st.title("Publish Escape Road Game with Streamlit")


def find_available_port(start=8502, end=8600):
    for port in range(start, end):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                sock.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    raise RuntimeError("No available port found for the local game server.")


def start_local_static_server():
    if hasattr(st, "_local_static_server"):
        return st._local_static_server_port

    port = find_available_port()
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(BASE_DIR))
    httpd = socketserver.TCPServer(("127.0.0.1", port), handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    st._local_static_server = httpd
    st._local_static_server_port = port
    return port


if not HTML_PATH.exists():
    st.error(f"Could not find {HTML_PATH}. Place the game files in the same folder as this script.")
else:
    st.markdown(
        "This app hosts the local `index.html` game page on a small HTTP server and embeds it with an iframe. "
        "This is more reliable for Unity WebGL than directly rendering the HTML content in Streamlit."
    )

    port = start_local_static_server()
    game_url = f"http://127.0.0.1:{port}/index.html"

    st.markdown(f"**Game URL:** {game_url}")
    iframe(game_url, height=900, width=1000)

    st.markdown(
        "---\n"
        "### Run locally\n"
        "1. Install Streamlit: `pip install streamlit`\n"
        "2. Run: `python -m streamlit run streamlit_publish.py`\n"
    )
