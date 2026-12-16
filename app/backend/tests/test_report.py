import pytest

LATHE, WOODCRAFT_BOARD = 11, 7


def report(client, headers):
    response = client.get("/api/report", headers=headers)
    assert response.status_code == 200, response.text
    return response.json()


def hall(data, name):
    return next(h for h in data["halls"] if h["name"] == name)


@pytest.mark.req("R1-34")
@pytest.mark.req("SG-11")
def test_report_santa_only(client, as_role):
    for role in ["halls_administrator", "hall_responsible", "electronics_technician", "seasonal_elf"]:
        response = client.get("/api/report", headers=as_role(role))
        assert response.status_code == 403
        assert response.json()["code"] == "FORBIDDEN_ROLE"
    assert client.get("/api/report").status_code == 401
    assert client.get("/api/report", headers=as_role("santa")).status_code == 200


@pytest.mark.req("R1-34")
def test_report_stations_with_role(client, as_role):
    data = report(client, as_role("santa"))
    el, wc = hall(data, "Electronics"), hall(data, "Woodcraft")
    assert (el["stations_with_role"], el["stations_total"]) == (9, 9)
    assert (wc["stations_with_role"], wc["stations_total"]) == (2, 3)


@pytest.mark.req("R1-34")
@pytest.mark.req("R1-16")
def test_report_open_requests_no_role(client, as_role):
    headers = as_role("santa")
    assert hall(report(client, headers), "Woodcraft")["open_requests_no_role"] == 0
    options = client.get("/api/requests/options", headers=headers).json()
    lathe = next(s for h in options["halls"] for s in h["stations"] if s["id"] == LATHE)
    board = next(b for b in lathe["boards"] if b["id"] == WOODCRAFT_BOARD + 1)
    body = {"station_id": LATHE, "board_id": board["id"], "card_ids": [c["id"] for c in board["cards"]],
            "reason": "New fixture.", "stop_card_hung": True}
    assert client.post("/api/requests", json=body, headers=headers).status_code == 201
    data = report(client, headers)
    assert hall(data, "Woodcraft")["open_requests_no_role"] == 1
    assert hall(data, "Electronics")["open_requests_no_role"] == 0


@pytest.mark.req("R1-34")
def test_report_avg_days_by_close_month(client, as_role):
    data = report(client, as_role("santa"))
    assert data["months"] == ["2026-10", "2026-11", "2026-12"]
    months = hall(data, "Woodcraft")["months"]
    assert months["2026-11"]["avg_days"] == 2.1
    assert months["2026-11"]["closed_requests"] == 1
    assert months["2026-10"]["avg_days"] is None
    assert months["2026-12"]["avg_days"] is None
    assert hall(data, "Electronics")["months"]["2026-11"]["avg_days"] is None


@pytest.mark.req("R1-34")
@pytest.mark.req("R1-32")
def test_report_notes_by_hall_month(client, as_role):
    data = report(client, as_role("santa"))
    el = hall(data, "Electronics")["months"]
    wc = hall(data, "Woodcraft")["months"]
    assert [el[m]["notes"] for m in data["months"]] == [0, 1, 1]
    assert [wc[m]["notes"] for m in data["months"]] == [1, 1, 0]


@pytest.mark.req("SG-11")
def test_report_guide_counts(client, as_role):
    data = report(client, as_role("santa"))
    el = hall(data, "Electronics")["months"]
    assert [(el[m]["guide_new"], el[m]["guide_repeat"]) for m in data["months"]] == [(14, 5), (7, 16), (2, 9)]
    for name in ["Woodcraft", "Textiles", "Books & Games"]:
        assert all(v["guide_new"] == 0 and v["guide_repeat"] == 0 for v in hall(data, name)["months"].values())


@pytest.mark.req("SG-11")
def test_report_sheets_and_open_questions(client, as_role):
    data = report(client, as_role("santa"))
    el = hall(data, "Electronics")
    assert (el["printed_sheets"], el["open_questions"]) == (17, 4)
    assert (hall(data, "Woodcraft")["printed_sheets"], hall(data, "Woodcraft")["open_questions"]) == (0, 0)


@pytest.mark.req("R1-34")
@pytest.mark.req("SG-11")
def test_report_months_include_current(client, app, as_role):
    from datetime import timedelta

    app.state.clock.advance(timedelta(days=60))  # 2027-02-12: nothing recorded in Feb
    data = report(client, as_role("santa"))
    assert data["months"][-1] == "2027-02"
    month = hall(data, "Electronics")["months"]["2027-02"]
    assert month == {"avg_days": None, "closed_requests": 0, "notes": 0, "guide_new": 0, "guide_repeat": 0}


def _close(app, created, closed, station=3, board=1):
    from sqlmodel import Session

    from server.models import ChangeRequest

    with Session(app.state.engine) as db:
        db.add(ChangeRequest(station_id=station, board_id=board, reason="Rev E arrives.", created_at=created,
                             closed_at=closed))
        db.commit()


@pytest.mark.req("R1-34")
def test_report_groups_by_month_of_closing_in_utc_and_averages(client, app, as_role):
    from datetime import datetime, timezone

    def at(*args):
        return datetime(*args, tzinfo=timezone.utc)

    # created in November, closed 00:00 UTC on 1 December: counts in December (2.5 days)
    _close(app, at(2026, 11, 28, 12), at(2026, 12, 1, 0, 0))
    # closed one second before midnight UTC on 30 November: counts in November (10 days)
    _close(app, at(2026, 11, 20, 23, 59, 59), at(2026, 11, 30, 23, 59, 59))
    # a second request closed in December: the hall-month average is over both ((2.5 + 1.5) / 2)
    _close(app, at(2026, 12, 2, 0), at(2026, 12, 3, 12))
    months = hall(report(client, as_role("santa")), "Electronics")["months"]
    assert (months["2026-12"]["closed_requests"], months["2026-12"]["avg_days"]) == (2, 2.0)
    assert (months["2026-11"]["closed_requests"], months["2026-11"]["avg_days"]) == (1, 10.0)
    assert months["2026-10"]["closed_requests"] == 0 and months["2026-10"]["avg_days"] is None


@pytest.mark.req("R1-34")
def test_report_month_appears_for_a_close_only_month(client, app, as_role):
    from datetime import datetime, timezone

    _close(app, datetime(2026, 8, 30, tzinfo=timezone.utc), datetime(2026, 9, 1, tzinfo=timezone.utc))
    data = report(client, as_role("santa"))
    assert data["months"] == ["2026-09", "2026-10", "2026-11", "2026-12"]
    assert hall(data, "Electronics")["months"]["2026-09"]["closed_requests"] == 1
    assert "2026-08" not in data["months"]


def _keys(value, found):
    if isinstance(value, dict):
        for key, item in value.items():
            found.append(key)
            _keys(item, found)
    elif isinstance(value, list):
        for item in value:
            _keys(item, found)


@pytest.mark.req("R1-34")
@pytest.mark.req("SG-11")
def test_report_has_no_station_or_person_keys(client, as_role):
    found: list = []
    _keys(report(client, as_role("santa")), found)
    for key in found:
        for word in ["station", "shift", "role", "elf", "person", "user", "author", "worker"]:
            if word in key:
                assert key in ("stations_with_role", "stations_total", "open_requests_no_role"), key


@pytest.mark.req("R1-33")
def test_pilot_board_at_six_stations(client, as_role):
    headers = as_role("santa")
    holding = []
    for sid in range(1, 10):
        detail = client.get("/api/stations/%d" % sid, headers=headers).json()
        if any(b["code"] == "EL-03" and b["cards"] for b in detail["boards"]):
            holding.append(detail["name"])
    assert holding == ["Component fitting", "Soldering", "Flashing", "Module assembly", "Calibration", "Board repair"]
