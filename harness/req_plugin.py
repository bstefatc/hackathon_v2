"""pytest plugin for harness/verify.py: records every test's outcome and IDs as JSON.

Loaded with `-p req_plugin` (harness/ on PYTHONPATH). Writes to $REQ_PLUGIN_OUT.
IDs (harness/req_ids.py) come from @pytest.mark.req("US-1.1") markers and from the test id. A marker
argument that is no such ID, such as "R1-01", is left out; the test is recorded all the same.
"""
import json
import os

from req_ids import ID_RE

_tests = {}


def _entry(nodeid):
    return _tests.setdefault(nodeid, {"id": nodeid, "reqs": [], "outcome": "passed", "message": ""})


def pytest_configure(config):
    config.addinivalue_line("markers", "req(id): story or requirement id")


def pytest_collection_finish(session):
    for item in session.items:
        reqs = set(ID_RE.findall(item.nodeid))
        for mark in item.iter_markers("req"):
            for arg in mark.args:
                reqs.update(ID_RE.findall(str(arg)))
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
