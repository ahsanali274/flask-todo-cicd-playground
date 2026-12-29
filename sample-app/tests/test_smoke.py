"""Smoke test for flask-todo: /healthz answers 200 without a real Postgres."""

import os
import pathlib
import sys

SAMPLE_APP = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SAMPLE_APP))
os.environ.setdefault("DATABASE_URL", "postgresql://stub:stub@localhost:5432/stub")


def test_healthz_returns_200() -> None:
    import app as flask_todo

    client = flask_todo.app.test_client()
    resp = client.get("/healthz")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok"}
