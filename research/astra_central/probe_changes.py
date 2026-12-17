"""Compare snapshots through public functions. All inputs are artificial."""

from copy import deepcopy
import json
import sys


def display():
    import chain
    from final_audit import digest
    from jra_ticket_tree_renderer import TicketTreeError

    out = {}
    for market in (True, False):
        case = "observed" if market else "missing"
        q, _, final, h, c = chain.assemble(market=market)

        def build(f):
            state, text = chain.build_publication(
                f, health=h, contract=c, published_at=chain.DAY + "14:58:00+09:00", run_url="synthetic"
            )
            assert not state["user_delivery_verified"] and state["published_at"] is None
            return dict(
                missing="比較観測不足" in text,
                number="外部変動 100.000" in text,
                fallback="正本券面の個別表示" in text,
                count=state["ticket_count"],
                total=state["total_investment"],
            )

        before = deepcopy(final)
        normal = build(final)
        assert before == final
        final["aki_information_gate"] = dict(
            q["aki_information_gate"], status="LIMITED" if market else "KNOWN"
        )
        final["sha256"] = digest(final)
        direct = "RENDERED"
        try:
            chain.render_ticket_tree(final)
        except TicketTreeError as exc:
            direct = str(exc)
        wrapped = build(final)
        assert (normal["count"], normal["total"]) == (wrapped["count"], wrapped["total"])
        out[case] = dict(normal=normal, disagreement_direct=direct, disagreement_wrapped=wrapped)
    return out


def matched():
    from hashlib import sha256
    import quality_audit as qa
    from test_source_candidate import J, CUTOFF

    labels = [
        "reference",
        "hc_unknown",
        "hc_miho",
        "hc_no_lap",
        "hc_sentinel",
        "hc_before_training_day",
        "hc_missing_id",
        "hc_missing_hash",
    ]
    results = {}
    for label in labels:
        b = qa.fixture(label)
        cells = {}
        for revision in (None, "R4", "R5", "R6", "R10"):
            try:
                a = J.build_artifact(deepcopy(b), CUTOFF, revision)
                ok, details = J.verify_artifact_raw(a)
                statuses = [
                    x["match_status"]
                    for x in a.get("jra_registered_common", {}).get("workout", {}).get("runners", [])
                ]
                value = dict(
                    regenerated=ok,
                    first=statuses[0] if statuses else None,
                    digest=sha256(
                        json.dumps(a, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()
                    ).hexdigest(),
                )
                if not ok:
                    value["failed_checks"] = len(details)
            except J.JravanSourceError as exc:
                value = dict(rejected=str(exc))
            cells[revision or "default"] = value
        assert cells[J.ADAPTER_REVISION] == cells["default"]
        results[label] = cells
    return dict(current=J.ADAPTER_REVISION, cases=results)


if __name__ == "__main__":
    fn = {"display": display, "matched": matched}[sys.argv[1]]
    print(json.dumps(fn(), sort_keys=True, indent=2, ensure_ascii=False))
