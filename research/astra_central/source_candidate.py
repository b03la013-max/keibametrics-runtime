"""Offline preflight for synthetic JRA-VAN cases. No runtime registration.
Keep the historical R1–R4 replayers unchanged. Check *before* build, not during replay.
"""

import datetime as dt
import jravan_source as J


def _check(condition, code):
    if not condition:
        raise J.JravanSourceError("ASTRA_" + code)


def _date(raw, label):
    if len(raw) == 8 and raw.isascii() and raw.isdigit():
        try:
            return dt.datetime.strptime(raw, "%Y%m%d").date()
        except ValueError:
            pass
    raise J.JravanSourceError("ASTRA_INVALID_DATE:" + label)


def _instant(value):
    try:
        stamp = J._ts(value)
        _check(stamp.utcoffset() is not None, "TIMEZONE_REQUIRED")
        return stamp.astimezone(J.JST)
    except (TypeError, ValueError, OverflowError) as exc:
        raise J.JravanSourceError("ASTRA_INVALID_INSTANT") from exc


def _id(value, size, label):
    _check(
        len(value) == size and value.isascii() and value.isdigit() and int(value) > 0,
        "INVALID_ID:" + label,
    )
    return value


def _masters(raws, kind, freeze):
    # Compare only rows tied at the *maximum* date. Never infer precedence
    # from retirement flags or byte ordering. Equal copies are harmless.
    groups = {}
    for row in raws:
        code = _id(J.F(row, 12, 5), 5, kind)
        made = _date(J.F(row, 4, 8), kind)
        _check(made <= freeze.date(), "MASTER_AFTER_FREEZE:" + kind)
        groups.setdefault(code, {}).setdefault(made, set()).add(row)
    for dates in groups.values():
        _check(len(dates[max(dates)]) == 1, "AMBIGUOUS_LATEST:" + kind)


# Last byte actually consulted in the public readers, 1-based. These
# lower bounds are intentionally independent of any private record spec.
MINIMUM = dict(
    RA=890, SE=535, UM=434, KS=3199, CH=2888, HC=58, WC=103, O1=267, WH=845, AV=37, WE=40, JC=158, TC=43
)


def preflight(bundle, prediction_cutoff):
    from workout_candidate import check_identification

    check_identification(bundle)
    freeze = _instant(bundle.get("collected_at"))
    _check(freeze <= _instant(prediction_cutoff), "FREEZE_AFTER_CUTOFF")

    decoded = {}

    def rows(k):
        if k not in decoded:
            decoded[k] = J.decode_records(bundle["records"].get(k), k)
            for row in decoded[k]:
                _check(len(row) >= MINIMUM[k[-2:]], "TRUNCATED:" + k)
        return decoded[k]

    # A supplied creation date must be a real calendar date by freeze
    # (day precision alone cannot prove same-day availability).
    for kind in ("RA", "SE", "UM", "PAST_RA", "PAST_SE", "HC", "WC", "SD_RA", "SD_SE"):
        for row in rows(kind):
            made = J.F(row, 4, 8)
            if made:
                _check(_date(made, kind) <= freeze.date(), "MADE_AFTER_FREEZE:" + kind)
            if kind in ("HC", "WC") and J.F(row, 3, 1) != "0":
                day = _date(J.F(row, 13, 8), kind)
                _check(day <= freeze.date(), "TRAINING_AFTER_FREEZE:" + kind)
                _id(J.F(row, 25, 10), 10, kind)

    ra = rows("RA")
    _check(len(ra) == 1, "TARGET_RA_COUNT")
    key = J.race_key(ra[0])
    d8 = key[:8]
    _check(J.F(ra[0], 3, 1) not in J.RESULT_KUBUN | J.SAME_DAY_FINAL_KUBUN, "RESULT_RA")
    horses, numbers = set(), set()
    for row in rows("SE"):
        x = J.parse_se(row)
        no = x["horse_no"]
        _check(no and no not in numbers, "INVALID_NUMBER")
        numbers.add(no)
        horse = _id(x["horse_id"], 10, "SE")
        _check(horse not in horses, "DUPLICATE_HORSE")
        horses.add(horse)
        _check(x["data_kubun"] not in J.SAME_DAY_FINAL_KUBUN, "RESULT_SE")
        # Public #729 separates post-start events from pre-race exclusions.
        # Unknown markers require clarification, not a guessed scratch.
        _check(x["abnormal"] in {"", "0", "1", "2", "3"}, "NON_PRERACE_OR_UNKNOWN_SE_EVENT")
        _id(x["jockey_code"], 5, "SE_KS")
        _id(x["trainer_code"], 5, "SE_CH")
    # Evidence containing two states for the same publication instant cannot
    # establish their order. Distinguish type and meeting before comparing.
    for kind in ("WE", "O1", "WH", "TC", "JC"):
        seen = {}
        for row in rows(kind):
            if kind == "WE":
                if J.F(row, 12, 10) != key[:10]:
                    continue
                _check(J.F(row, 12, 14) == key[:14], "WE_MEETING_MISMATCH")
                at = J.F(row, 26, 8)
            else:
                if J.race_key(row) != key:
                    continue
                at = J.F(row, 28, 8)
            if kind == "JC":
                _check(J.I(row, 36, 2) in numbers, "UNKNOWN_JC_NUMBER")
            if kind in ("O1", "WH"):
                offsets = range(44, 268, 8) if kind == "O1" else range(36, 846, 45)
                present = [number for pos in offsets if (number := J.I(row, pos, 2))]
                _check(len(set(present)) == len(present), "DUPLICATE_ENTRY:" + kind)
                _check(set(present) <= numbers, "UNKNOWN_ENTRY:" + kind)
            if at == J.UNANNOUNCED and kind in {"O1", "JC", "TC"}:
                continue
            ident = (at, J.I(row, 36, 2) if kind == "JC" else None)
            _check(seen.setdefault(ident, row) == row, "AMBIGUOUS_ANNOUNCEMENT:" + kind)
    for row in rows("AV"):
        if J.race_key(row) == key:
            _check(J.announced_at(d8, J.F(row, 28, 8)) <= freeze, "AV_AFTER_FREEZE")
            _check(J.I(row, 36, 2) in numbers, "UNKNOWN_AV_NUMBER")
    for kind in ("KS", "CH"):
        _masters(rows(kind), kind, freeze)
    for kind, identify in (
        ("UM", lambda b: _id(J.F(b, 12, 10), 10, "UM")),
        ("PAST_RA", J.race_key),
        ("SD_RA", J.race_key),
        ("PAST_SE", lambda b: (J.race_key(b), _id(J.F(b, 31, 10), 10, "PAST_SE"))),
        ("SD_SE", lambda b: (J.race_key(b), J.I(b, 29, 2))),
    ):
        seen = set()
        for row in rows(kind):
            identity = identify(row)
            _check(identity not in seen, "DUPLICATE:" + kind)
            seen.add(identity)
            if kind in ("PAST_RA", "PAST_SE"):
                day = _date(J.race_key(row)[:8], kind)
                _check(day <= freeze.date() and day < _date(d8, "RA"), "PAST_AFTER_FREEZE:" + kind)
            if kind == "SD_RA":
                _check(identity[:14] == key[:14], "OTHER_MEETING")
                post = J.F(row, 874, 4)
                _check(len(post) == 4 and post.isdigit(), "INVALID_SD_POST")
                try:
                    instant = dt.datetime.strptime(d8 + post, "%Y%m%d%H%M").replace(tzinfo=J.JST)
                except ValueError as exc:
                    raise J.JravanSourceError("ASTRA_INVALID_SD_POST") from exc
                _check(instant < freeze, "SD_NOT_STARTED")


def build_candidate(bundle, prediction_cutoff):
    preflight(bundle, prediction_cutoff)
    return J.build_artifact(bundle, prediction_cutoff)
