import os
import re
import socket
from datetime import datetime, timezone

from flask import Flask, jsonify
from markupsafe import escape

application = Flask(__name__)

VERSION = "1.1.0"
STARTED = datetime.now(timezone.utc).isoformat(timespec="seconds")

# Values of variables whose names look like credentials are masked on the page.
SENSITIVE = re.compile(r"PASS|SECRET|TOKEN|KEY|CREDENTIAL|AUTH|PRIVATE", re.IGNORECASE)

STYLE = """
body{font-family:system-ui;max-width:64rem;margin:4rem auto;padding:0 1rem;color:#1f2328}
table{border-collapse:collapse;width:100%;margin-top:1.5rem;font-size:.9rem}
th,td{text-align:left;padding:.4rem .75rem;border-bottom:1px solid #d0d7de;vertical-align:top}
th{background:#f6f8fa;position:sticky;top:0}
tr:nth-child(even) td{background:#fafbfc}
td:first-child{font-family:ui-monospace,monospace;white-space:nowrap;font-weight:600}
td:last-child{font-family:ui-monospace,monospace;word-break:break-all}
.masked{color:#8c959f;font-style:italic}
"""


def env_rows():
    rows = []
    for name, value in sorted(os.environ.items()):
        if SENSITIVE.search(name):
            cell = '<span class="masked">(hidden)</span>'
        else:
            cell = escape(value)
        rows.append(f"<tr><td>{escape(name)}</td><td>{cell}</td></tr>")
    return "".join(rows)


@application.route("/")
def index():
    return (
        f"<!doctype html><title>ocp-webhook-demo</title><style>{STYLE}</style>"
        f"<h1>Hello from OpenShift</h1>"
        f"<p>Version <b>{VERSION}</b> &middot; pod <code>{socket.gethostname()}</code></p>"
        f"<p>Built from commit <code>{os.environ.get('OPENSHIFT_BUILD_COMMIT', 'local')[:7]}</code>, "
        f"started {STARTED}</p>"
        f"<h2>Environment variables ({len(os.environ)})</h2>"
        f"<table><thead><tr><th>Name</th><th>Value</th></tr></thead>"
        f"<tbody>{env_rows()}</tbody></table>"
    )


@application.route("/healthz")
def healthz():
    return jsonify(status="ok", version=VERSION)


if __name__ == "__main__":
    application.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
