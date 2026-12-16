"""pytest plugin for harness/verify.py: records every test's outcome and REQ IDs as JSON.

Loaded with `-p req_plugin` (harness/ on PYTHONPATH). Writes to $REQ_PLUGIN_OUT.
REQ IDs come from @pytest.mark.req("FR-ORG-01") markers and any FR-XXX-nn/NFR-nn in the test id.
"""
import json
import os
import re

ID_RE = re.compile(r"\b(?:FR-[A-Z]{2,5}-\d{2}|NFR-\d{2})\b")  # as harness/verify.py
_tests = {}


def _entry(nodeid):
    return _tests.setdefault(nodeid, {"id": nodeid, "reqs": [], "outcome": "passed", "message": ""})


def pytest_configure(config):
    config.addinivalue_line("markers", "req(id): requirement id")


def pytest_collection_finish(session):
    for item in session.items:
        reqs = set(ID_RE.findall(item.nodeid))
        for mark in item.iter_markers("req"):
            reqs.update(str(a) for a in mark.args)
        _entry(item.nodeid)["reqs"] = sorted(reqs)


def pytest_runtest_logreport(report):
    entry = _entry(report.nodeid)
    if report.failed and entry["outcome"] != "failed":
        entry["outcome"] = "failed"
        entry["message"] = (report.longreprtext or "")[-1500:]
    elif report.skipped and entry["outcome"] == "passed":
        entry["outcome"] = "skipped"


def pytest_collectreport(report):
    if report.failed:
        entry = _entry(report.nodeid or "<collection>")
        entry["outcome"] = "failed"
        entry["message"] = (report.longreprtext or "")[-1500:]


def pytest_sessionfinish(session, exitstatus):
    out = os.environ.get("REQ_PLUGIN_OUT")
    if out:
        with open(out, "w") as fh:
            json.dump(list(_tests.values()), fh)
