"""
Simple HTTP Server for Phase Dashboards
Serves the UI dashboards on http://localhost:8000
"""

import http.server
import socketserver
import webbrowser
import os
from pathlib import Path

# Configuration
PORT = 8000
# Serve from the parent directory (boat_rockerz_reviews) to access all folders
DIRECTORY = Path(__file__).parent.parent

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DIRECTORY), **kwargs)
    
    def end_headers(self):
        # Add CORS headers
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        super().end_headers()

def start_server():
    """Start the HTTP server and open the browser"""
    
    # Change to the UI directory
    os.chdir(DIRECTORY)
    
    # Create the server
    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        print("=" * 70)
        print(f"🚀 Server started successfully!")
        print(f"📁 Serving files from: {DIRECTORY}")
        print("=" * 70)
        print(f"\n📊 Access your dashboards at:")
        print(f"   Main Dashboard: http://localhost:{PORT}/index.html")
        print(f"   Phase 1: http://localhost:{PORT}/UI/phase1.html")
        print(f"   Phase 2: http://localhost:{PORT}/UI/phase2.html")
        print(f"   Phase 3: http://localhost:{PORT}/UI/phase3.html")
        print(f"\n⚠️  Press Ctrl+C to stop the server")
        print("=" * 70)
        
        # Open the main dashboard in default browser
        webbrowser.open(f'http://localhost:{PORT}/index.html')
        
        # Start serving
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n🛑 Server stopped.")
            print("=" * 70)

if __name__ == "__main__":
    start_server()
