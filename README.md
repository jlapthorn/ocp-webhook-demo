# ocp-webhook-demo

#Test

Minimal Flask app built on OpenShift with the Python S2I builder.
Every push to `main` triggers a rebuild via a GitHub webhook
(`webhooks.lapthorn.me` → Nginx Proxy Manager → BuildConfig webhook).

- `/` – shows version, pod name and the commit it was built from
- `/healthz` – JSON health check

S2I runs `gunicorn wsgi` automatically on port 8080.

Run locally:

```bash
pip install -r requirements.txt
python wsgi.py
```

