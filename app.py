"""Application Flask de démonstration, déployée par PaaS Proxmox."""
import os
import socket
from datetime import datetime

from flask import Flask

app = Flask(__name__)

STARTED_AT = datetime.now()


@app.get("/")
def index():
    hostname = socket.gethostname()
    return f"""<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>test-cloud</title>
  <style>
    body {{ font-family: system-ui, sans-serif; margin: 0; padding: 48px 24px;
            background: #0f172a; color: #e2e8f0; text-align: center; }}
    h1 {{ margin: 0 0 8px; font-size: 32px; }}
    p {{ color: #94a3b8; margin: 4px 0; }}
    code {{ background: #1e293b; padding: 2px 6px; border-radius: 4px; color: #e2e8f0; }}
  </style>
</head>
<body>
  <h1>test-cloud fonctionne</h1>
  <p>Servi par <code>{hostname}</code> avec Flask</p>
  <p>Démarré à {STARTED_AT:%H:%M:%S}, il est {datetime.now():%H:%M:%S}</p>
</body>
</html>"""


@app.get("/health")
def health():
    return {"ok": True, "host": socket.gethostname()}


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    app.run(host="0.0.0.0", port=port)
