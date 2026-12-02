import os
import socket
from datetime import datetime, timezone

from flask import Flask, jsonify

application = Flask(__name__)

VERSION = "1.0.2"
STARTED = datetime.now(timezone.utc).isoformat(timespec="seconds")


@application.route("/")
def index():
    return (
        "<!doctype html><title>ocp-webhook-demo</title>"
        "<style>body{font-family:system-ui;max-width:40rem;margin:4rem auto;padding:0 1rem}</style>"
        f"<h1>Hello from OpenShift</h1>"
        f"<p>Version <b>{VERSION}</b> &middot; pod <code>{socket.gethostname()}</code></p>"
        f"<p>Built from commit <code>{os.environ.get('OPENSHIFT_BUILD_COMMIT', 'local')[:7]}</code>, "
        f"started {STARTED}</p>"
    )


@application.route("/healthz")
def healthz():
    return jsonify(status="ok", version=VERSION)


if __name__ == "__main__":
    application.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
