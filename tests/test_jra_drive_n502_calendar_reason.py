"""Drive HQ3 FAMILY PFS CP003 (F53) n502: an idle exit after an official-calendar 403 with no plan
reports CALENDAR_ACCESS_DENIED_NO_CHAIN (display only; continuation unchanged).

mocked_run is copied from Astra f53_probe.py; the cases from f53_regress.py. No network, no git, no dispatch.
"""
import json
import os
import sys
from contextlib import ExitStack, redirect_stdout
from datetime import datetime, timedelta, timezone
from email.message import Message
from hashlib import sha256
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from urllib.error import HTTPError


def mocked_run(
    module, date, *, code=403, loop=True, case="bootstrap", attempt=2, at=None
):
    if at is None:
        at = date + "T02:21:28.498594+09:00"
    start = datetime.fromisoformat(at)
    assert start.astimezone(timezone(timedelta(hours=9))).date().isoformat() == date

    class Fixed(datetime):
        @classmethod
        def now(cls, tz=None):
            return start.astimezone(tz) if tz else start.replace(tzinfo=None)

    trace = []

    def failure():
        exc = HTTPError(
            "https://calendar.invalid/example", code, "simulated", Message(), None
        )
        exc.official_request = dict(
            url=exc.url, phase="CONNECT_TLS_OR_RESPONSE_HEADERS", attempt=attempt
        )
        return exc

    def meetings(d):
        trace.append(["calendar", d])
        if case in ("none", "cached", "resumed"):
            return []
        if case == "invalid":
            return None
        if case == "after_calendar":
            return ["東京"]
        raise failure()

    def resolve(d, v):
        trace.append(["resolve", d, v])
        if case == "after_calendar":
            raise failure()
        raise AssertionError("unexpected resolve")

    def forbidden(*a, **kw):
        raise AssertionError("external side effect")

    def nothing(*a, **kw):
        return []

    with TemporaryDirectory() as folder, ExitStack() as g:
        root = Path(folder)
        cfg = root / "runtime/jra_race_day_plan"
        status = root / "runtime/jra_race_day_status"
        public = root / "output"
        if case in ("resumed", "disabled", "stale"):
            cfg.mkdir(parents=True)
            previous = {
                date + ":ALL": dict(
                    status="OFFICIAL_DAY_PLAN_UNAVAILABLE",
                    source_fault=dict(
                        stage="OFFICIAL_CALENDAR", http_status=403, access_denied=True
                    ),
                    first_observed_at=at,
                )
            }
            (cfg / (date + ".schedule.json")).write_text(json.dumps(previous))
        if case == "cached":
            cfg.mkdir(parents=True)
            (cfg / (date + ".json")).write_text(
                json.dumps(dict(race_date=date, all_races=True))
            )
        if case == "pending":
            cfg.mkdir(parents=True)
            r = "KM-JRA-TKY-" + date.replace("-", "") + "-R01"
            cell = dict(
                routing_basis="EXISTING_APPROVED_PLAN_FRESH_RESOLVER_REQUIRED",
                dispatch_window_close=date + "T10:00:00+09:00",
                post=date + "T10:30:00+09:00",
                venue="東京",
                race_no=1,
            )
            (cfg / (date + ".schedule.json")).write_text(json.dumps({r: cell}))
        g.enter_context(
            patch.dict(os.environ, dict(GITHUB_OUTPUT=str(public)), clear=True)
        )
        g.enter_context(patch.object(module._dt, "datetime", Fixed))
        g.enter_context(patch.object(module.time, "sleep", forbidden))
        g.enter_context(patch.object(module.subprocess, "run", forbidden))
        g.enter_context(patch("urllib.request.urlopen", forbidden))
        g.enter_context(patch("socket.create_connection", forbidden))
        targets = dict(
            resolve_meetings=meetings,
            resolve_day=resolve,
            observed_resolver_runs=nothing,
            observed_source_runs=nothing,
            observed_formal_runs=nothing,
            _commit=nothing,
            _rebase_generated=lambda *a: True,
            request_postresult_worker=nothing,
            _gh_dispatch=forbidden,
        )
        for k, v in targets.items():
            g.enter_context(patch.object(module, k, v))
        out = StringIO()
        args = ["--date", date, "--repo-root", str(root)]
        if case != "disabled":
            args += ["--all-races-default"]
        if loop:
            args += ["--loop-until", "17:30", "--max-loop-seconds", "0"]
        with redirect_stdout(out):
            rc = module.main(args)
        log = out.getvalue().splitlines()
        stop = [
            s.split("=", 1)[-1]
            for s in log
            if s.startswith("AUTOPILOT_WORKER_CONTROL=")
        ]
        assert len(stop) == 1 and rc == 0
        ctrl = json.loads(stop[0])
        rest = [s for s in log if not s.startswith("AUTOPILOT_WORKER_CONTROL=")]
        assert not any('"error":' in s for s in rest if '"races"' not in s), rest

        def read(file):
            return json.loads(file.read_text()) if file.exists() else {}

        files = {
            str(p.relative_to(root)): sha256(p.read_bytes()).hexdigest()
            for p in root.rglob("*")
            if p.is_file()
        }
        record = read(cfg / (date + ".schedule.json")).get(date + ":ALL", {})
        rows = read(status / (date + ".json")).get("races", [])
        assert not list(root.rglob("*intent*"))
        return dict(
            date=date,
            reason=ctrl["reason"],
            continuation=ctrl["continue_worker"],
            flag=public.read_text().strip(),
            files=files,
            others=sha256("\n".join(rest).encode()).hexdigest(),
            trace=trace,
            summary=record.get("status"),
            stage=record.get("source_fault", {}).get("stage"),
            http=record.get("source_fault", {}).get("http_status"),
            status=[r["state"] for r in rows],
        )



import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime/jra_source_runtime"))
import jra_race_day_autopilot as a  # noqa: E402

DENIED = "CALENDAR_ACCESS_DENIED_NO_CHAIN"
IDLE = "NO_PENDING_WORK_NO_CHAIN"
DATE = "2026-12-28"


@pytest.mark.parametrize("loop,attempt", [(False, 1), (True, 1), (True, 2)])
def test_403_reason(loop, attempt):
    p = mocked_run(a, DATE, loop=loop, attempt=attempt)
    assert p["flag"] == "continue_worker=false" and not p["continuation"]
    assert p["trace"] == [["calendar", DATE]] and p["http"] == 403 and p["stage"] == "OFFICIAL_CALENDAR"
    assert p["status"] == ["OFFICIAL_DAY_PLAN_UNAVAILABLE"]
    assert p["reason"] == DENIED


@pytest.mark.parametrize(
    "case,code,reason",
    [
        ("bootstrap", 500, IDLE),
        ("bootstrap", 404, IDLE),
        ("bootstrap", 401, IDLE),
        ("bootstrap", 429, IDLE),
        ("none", 200, "NO_OFFICIAL_MEETINGS"),
        ("resumed", 200, "NO_OFFICIAL_MEETINGS"),
        ("invalid", 200, IDLE),
        ("stale", 500, IDLE),
        ("disabled", 403, IDLE),
        ("after_calendar", 403, IDLE),
        ("pending", 403, "BOUNDED_WORKER_COMPLETE"),
    ],
)
def test_contrast(case, code, reason):
    p = mocked_run(a, DATE, case=case, code=code)
    assert p["reason"] == reason
    assert p["continuation"] == (case == "pending")
    assert p["flag"] == "continue_worker=" + str(case == "pending").lower()
    if case == "disabled":
        assert not p["trace"]
    if case in ("none", "resumed"):
        assert p["summary"] is None
    if case == "after_calendar":
        assert p["stage"] == "OFFICIAL_DAY_PLAN"
