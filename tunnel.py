"""tunnel.py — Start a public ngrok tunnel to PulseGrid AI (port 8501)"""
from pyngrok import ngrok, conf
import time, sys

print("\n🚀 Starting public tunnel for PulseGrid AI...")
print("   Make sure 'streamlit run app.py' is already running!\n")

try:
    tunnel = ngrok.connect(8501, "http")
    url = tunnel.public_url
    print("=" * 55)
    print(f"  🌐  PUBLIC URL:  {url}")
    print("=" * 55)
    print("\n  Share this link with anyone — worldwide access!")
    print("  Press Ctrl+C to stop the tunnel.\n")
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\n⛔ Tunnel closed.")
    ngrok.disconnect(tunnel.public_url)
    sys.exit(0)
