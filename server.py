#!/usr/bin/env python3
"""
Locked In Escape Rooms — Localhost Full-Stack Server
Run: python3 server.py
Open: http://localhost:8000
Zero external dependencies required (uses Python standard library).
"""
import http.server
import socketserver
import os

PORT = 8000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

if __name__ == "__main__":
    with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
        print(f"====================================================")
        print(f" LOCKED IN ESCAPE ROOMS — LOCALHOST SERVER RUNNING")
        print(f" Open in browser: http://localhost:{PORT}")
        print(f" Press Ctrl+C to stop the server.")
        print(f"====================================================")
        httpd.serve_forever()
