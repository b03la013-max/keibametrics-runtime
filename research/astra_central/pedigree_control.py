"""Artificial population at the output boundary of build_corpus; no attestation simulated."""

import json
from datetime import date, datetime
import flow
from jra_pedigree_corpus import _clean_runs, _horse_identity
from jra_aki_capital_preflight import sha


def population(n, finish, *, homonym=False):
    def build(**kw):
        assert (
            datetime.fromisoformat(kw["prediction_cutoff"]) == datetime.fromisoformat(flow.L.FREEZE)
            and kw["race_date"] == "2099-01-01"
        )
        assert kw["exclude_race_id"] == flow.L.RACE and kw["exclude_obstacles"] is True
        horses = {}
        for i in range(n):
            h = dict(
                horse_name="テストウマ1" if homonym and not i else "架空産駒" + str(i),
                sire="テスト父",
                dam="仮想母" + str(i),
                damsire="テスト母父",
            )
            ident = _horse_identity(h)
            raw = [
                dict(
                    venue="中山",
                    surface="芝",
                    distance_m=1200,
                    body_weight=484,
                    field_size=10,
                    finish=finish,
                    date=f"2098-{m:02d}-01",
                    race_name="架空オープン",
                )
                for m in [9, 10, 11]
            ]
            raw.extend(
                [
                    dict(raw[0], date="2099-01-01"),
                    dict(raw[0], date="2099-01-02"),
                    dict(
                        raw[0],
                        date="2098-12-01",
                        race_name="障害未勝利",
                        surface="芝ダ",
                        distance_m=3000,
                    ),
                ]
            )
            cleaned = _clean_runs(raw, date(2099, 1, 1), exclude_obstacles=True)
            assert [z["date"] for z in cleaned] == [z["date"] for z in raw[:3]]
            horses[ident] = dict(h, runs={v["date"]: v for v in cleaned})
        return dict(
            profile="SYNTHETIC_ONLY",
            horse_count=n,
            run_count=3 * n,
            horses=horses,
            manifest_sha256=sha(horses),
            snapshots=[],
            snapshot_count=0,
        )

    return build


def run():
    full = flow.sample()
    without = flow.sample()
    del without["records"]["UM"]
    out = {}
    baseline = flow.compile_bundle(full)
    for label, b, n, finish, homonym in [
        ("no_population", full, 0, 1, False),
        ("three", full, 3, 1, False),
        ("four", full, 4, 1, False),
        ("four_poor", full, 4, 9, False),
        ("missing_um", without, 4, 1, False),
        ("same_name", full, 4, 1, True),
    ]:
        compiled = flow.compile_bundle(b, synthetic_population=population(n, finish, homonym=homonym))
        delta = flow.contrast(baseline, compiled)
        out[label] = dict(
            bvi=[row["BVI"] for row in compiled["scores"].values()],
            zwin=[row["ZAI_WIN"] for row in compiled["scores"].values()],
            measured=compiled["trace_complete"],
            features=delta["changed_features"],
            indices=delta["changed_indices"],
            ready=compiled["ready"],
        )
    return out


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
