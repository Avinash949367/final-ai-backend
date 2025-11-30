import uvicorn
import os
import socket

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))

    # For local development, bind to local IP so Android emulator can connect
    # For production (Render), use 0.0.0.0
    if os.environ.get("RENDER"):
        host = "0.0.0.0"
    else:
        # Get local IP for Android emulator access
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        host = s.getsockname()[0]
        s.close()

    uvicorn.run("app:app", host=host, port=port)
