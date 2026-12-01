"""SalesGenie AI - Unified Startup Script
Starts both FastAPI backend (port 8000) and Streamlit frontend (port 8501).
Usage:
    python run_all.py
"""
import os
import signal
import subprocess
import sys
import time

def main():
    root_dir = os.path.dirname(os.path.abspath(__file__))
    python_exe = sys.executable

    print("=" * 60)
    print("🚀 Starting SalesGenie AI Platform...")
    print("=" * 60)

    env = os.environ.copy()
    env["PYTHONPATH"] = root_dir

    backend_cmd = [
        python_exe, "-m", "uvicorn", "backend.main:app",
        "--host", "0.0.0.0", "--port", "8000"
    ]
    frontend_cmd = [
        python_exe, "-m", "streamlit", "run", "frontend/app.py",
        "--server.port", "8501", "--server.headless", "true"
    ]

    print("📡 Launching FastAPI Backend on http://localhost:8000 ...")
    backend_proc = subprocess.Popen(backend_cmd, cwd=root_dir, env=env)

    time.sleep(2)

    print("💻 Launching Streamlit UI on http://localhost:8501 ...")
    frontend_proc = subprocess.Popen(frontend_cmd, cwd=root_dir, env=env)

    print("\n✅ SalesGenie AI is running!")
    print("👉 Streamlit UI: http://localhost:8501")
    print("👉 API Docs:    http://localhost:8000/docs")
    print("Press Ctrl+C to stop both services.\n")

    def handle_shutdown(signum, frame):
        print("\n🛑 Stopping SalesGenie AI services...")
        frontend_proc.terminate()
        backend_proc.terminate()
        sys.exit(0)

    signal.signal(signal.SIGINT, handle_shutdown)
    signal.signal(signal.SIGTERM, handle_shutdown)

    try:
        backend_proc.wait()
    except KeyboardInterrupt:
        handle_shutdown(None, None)

if __name__ == "__main__":
    main()
