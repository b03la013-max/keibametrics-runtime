"""JRA-VAN 経路の SOURCE（jravan_source）の検証。データは架空（実在の JV-Data を含めない）。"""
import base64, hashlib, sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "runtime" / "jra_source_runtime"))
import jravan_source as J  # noqa: E402


def rec(kind, length, fields):
    b = bytearray(b" " * length)
    b[0:2] = kind.encode()
    for pos, val in fields.items():
        v = val.encode("cp932") if isinstance(val, str) else val
        b[pos - 1:pos - 1 + len(v)] = v
    return bytes(b)


KEY = {12: "2099", 16: "0101", 20: "06", 22: "01", 24: "01", 26: "11"}  # 2099-01-01 中山 11R（架空）


def ra(key=KEY, post="1530", kubun="2"):
    return rec("RA", 1272, {3: kubun, **key, 33: "テストステークス", 632: "999", 698: "1200", 706: "10", 874: post, 884: "03",
                            888: "1", 889: "1", 890: "1"})


def se(no, hid, key=KEY, kubun="2", finish="00", jockey="01001", trainer="01101", abnormal="0"):
    return rec("SE", 555, {3: kubun, **key, 28: "1", 29: f"{no:02d}", 31: hid, 41: f"テストウマ{no}", 79: "1", 83: "04",
                           86: trainer, 91: "調教師", 289: "570", 297: jockey, 307: "騎手", 325: "480", 328: "+", 329: "004",
                           332: abnormal, 335: finish})


def ent(raws):
    return [{"b64": base64.b64encode(r).decode(), "sha256": hashlib.sha256(r).hexdigest()} for r in raws]


def bundle(**over):
    recs = {"RA": ent([ra()]), "SE": ent([se(1, "2095100001"), se(2, "2095100002"), se(3, "2095100003")])}
    past_key = {**KEY, 16: "1201", 12: "2098", 26: "05"}
    recs["PAST_RA"] = ent([ra(key=past_key, kubun="7")])
    recs["PAST_SE"] = ent([se(1, "2095100001", key=past_key, kubun="7", finish="02")])
    recs.update(over)
    return {"race_id": "KM-JRA-NKY-20990101-R11", "collected_at": "2099-01-01T14:50:00+09:00", "records": recs}


def test_build_from_raw_records_and_reparse():
    art = J.build_artifact(bundle(), "2099-01-01T15:00:00+09:00")
    assert art["race_id"] == "KM-JRA-NKY-20990101-R11"
    assert art["jra_race_context"]["race_class"] == "オープン" and art["jra_race_context"]["surface"] == "芝"
    r1 = art["jra_official_race_card_detail"]["runners"][0]
    assert r1["recent_runs"][0]["finish"] == 2 and r1["recent_runs"][0]["date"] == "2098-12-01"
    assert all(s["cutoff_relation"] == "PRE_CUTOFF" for s in art["sources"])
    ok, errs = J.verify_artifact_raw(art)
    assert ok, errs


def test_rejects_collection_after_cutoff():
    with pytest.raises(J.JravanSourceError, match="AFTER_CUTOFF"):
        J.build_artifact(bundle(), "2099-01-01T14:40:00+09:00")


def test_rejects_other_race_runner():
    other = {**KEY, 26: "10"}
    b = bundle(SE=ent([se(1, "2095100001"), se(2, "2095100002", key=other)]))
    with pytest.raises(J.JravanSourceError, match="RUNNER_RACE_MISMATCH"):
        J.build_artifact(b, "2099-01-01T15:00:00+09:00")


def test_rejects_result_in_card():
    b = bundle(SE=ent([se(1, "2095100001", kubun="7", finish="01"), se(2, "2095100002")]))
    with pytest.raises(J.JravanSourceError, match="FUTURE_RESULT"):
        J.build_artifact(b, "2099-01-01T15:00:00+09:00")


@pytest.mark.parametrize("code", ["4", "5", "6", "7"])
def test_rejects_post_start_abnormal_in_card(code):
    # 発走後に決まる異常区分（中止・失格・再騎乗・降着）は着順が空でも結果の漏れとして拒否する
    b = bundle(SE=ent([se(1, "2095100001", abnormal=code), se(2, "2095100002"), se(3, "2095100003")]))
    with pytest.raises(J.JravanSourceError, match="FUTURE_RESULT"):
        J.build_artifact(b, "2099-01-01T15:00:00+09:00")


@pytest.mark.parametrize("code", ["1", "2", "3"])
def test_pre_start_abnormal_is_scratched_not_rejected(code):
    b = bundle(SE=ent([se(1, "2095100001", abnormal=code), se(2, "2095100002"), se(3, "2095100003")]))
    art = J.build_artifact(b, "2099-01-01T15:00:00+09:00")
    ok, errs = J.verify_artifact_raw(art)
    assert ok, errs


def test_rejects_past_run_on_or_after_target_day():
    b = bundle(PAST_SE=ent([se(1, "2095100001", key={**KEY, 26: "05"}, kubun="7", finish="01")]))
    with pytest.raises(J.JravanSourceError, match="PAST_RUN_NOT_BEFORE_TARGET"):
        J.build_artifact(b, "2099-01-01T15:00:00+09:00")


def test_rejects_tampered_record():
    b = bundle()
    b["records"]["SE"][0]["sha256"] = "0" * 64
    with pytest.raises(J.JravanSourceError, match="HASH_INVALID"):
        J.build_artifact(b, "2099-01-01T15:00:00+09:00")


def test_race_identity_must_match():
    b = bundle()
    b["race_id"] = "KM-JRA-NKY-20990101-R10"
    with pytest.raises(J.JravanSourceError, match="RACE_IDENTITY"):
        J.build_artifact(b, "2099-01-01T15:00:00+09:00")


def test_app_signs_pass_and_verifies(monkeypatch):
    pytest.importorskip("fastapi")
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    from cryptography.hazmat.primitives import serialization
    raw = Ed25519PrivateKey.generate().private_bytes(serialization.Encoding.Raw, serialization.PrivateFormat.Raw,
                                                    serialization.NoEncryption())
    import app as A
    monkeypatch.setattr(A, "PRIVATE_B64", base64.b64encode(raw).decode())
    b = bundle()
    b["records"]["UM"] = []
    env = A.source_acquire_jravan({"family_id": "JRA", "race_id": b["race_id"], "prediction_cutoff": "2099-01-01T15:00:00+09:00",
                                   "jravan_bundle": b})
    assert A.verify_envelope(env)
    # 人物マスタが無いので formal_ready は False（署名つきの FAIL）
    assert env["receipt"]["status"] == "FAIL"
    assert "jravan_source_sha256" in env["receipt"]["runtime_hashes"]


def _signed_env(monkeypatch, trust, provider_override=None):
    pytest.importorskip("fastapi")
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    from cryptography.hazmat.primitives import serialization
    raw = Ed25519PrivateKey.generate().private_bytes(serialization.Encoding.Raw, serialization.PrivateFormat.Raw,
                                                    serialization.NoEncryption())
    import app as A
    monkeypatch.setattr(A, "PRIVATE_B64", base64.b64encode(raw).decode())
    b = bundle()
    art = J.build_artifact(b, "2099-01-01T15:00:00+09:00")
    if provider_override is not None:
        art["provider"] = provider_override
    env = A.signed_receipt(art["race_id"], "PASS", art)
    env["receipt_public_key_b64"] = A._public_b64()
    env["signer_trust_class"] = trust
    return env


def test_envelope_trust_class_is_bound_to_provider(monkeypatch):
    from verify_source_envelope import verify_payload
    env = _signed_env(monkeypatch, "PRIVATE_GHA_EPHEMERAL_ED25519_PLUS_GITHUB_OIDC_WITNESS_JRAVAN")
    assert verify_payload(env)["valid"] is True
    # JRA-VAN の信頼区分を公式経路の成果物に付けても通らない
    bad = _signed_env(monkeypatch, "PRIVATE_GHA_EPHEMERAL_ED25519_PLUS_GITHUB_OIDC_WITNESS_JRAVAN", provider_override="OFFICIAL")
    with pytest.raises(ValueError, match="TRUST_CLASS_INVALID"):
        verify_payload(bad)
    # JRA-VAN の成果物に公式経路の信頼区分を付けても通らない
    bad2 = _signed_env(monkeypatch, "GITHUB_ACTIONS_EPHEMERAL_ED25519_PLUS_GITHUB_OIDC_ATTESTATION")
    with pytest.raises(ValueError, match="TRUST_CLASS_INVALID"):
        verify_payload(bad2)


def test_jravan_attestation_requires_private_repo_witness(monkeypatch, tmp_path):
    import json
    import verify_source_attestation as V
    env = _signed_env(monkeypatch, "PRIVATE_GHA_EPHEMERAL_ED25519_PLUS_GITHUB_OIDC_WITNESS_JRAVAN")
    env.update(github_repository="b03la013-max/keibametrics-private-evidence", github_sha="a" * 40, github_run_id="123")
    p = tmp_path / "source_receipt_envelope.json"
    p.write_text(json.dumps(env, ensure_ascii=False))
    with pytest.raises(RuntimeError, match="OIDC_WITNESS_REQUIRED"):
        V.verify(p)
    env["github_repository"] = "someone/else"
    p.write_text(json.dumps(env, ensure_ascii=False))
    with pytest.raises(RuntimeError, match="CONTEXT_INVALID"):
        V.verify(p)


def o1(announced, odds, key=KEY):
    f = {3: "1", **key, 28: announced}
    for i, (no, v) in enumerate(odds.items()):
        p = 44 + i * 8
        f[p] = f"{no:02d}{int(v * 10):04d}{i + 1:02d}"
    return rec("O1", 962, f)


def we(announced, turf_now, turf_before, change="3"):
    return rec("WE", 42, {3: "1", 12: "2099", 16: "0101", 20: "06", 22: "01", 24: "01", 26: announced, 34: change,
                          35: "1", 36: turf_now, 37: "1", 38: "1", 39: turf_before, 40: "1"})


def test_aki_two_point_series_from_o1_history_with_going_from_we():
    b = bundle(O1=ent([o1("01011430", {1: 2.0, 2: 3.5, 3: 9.9}), o1("01011445", {1: 2.4, 2: 3.1, 3: 9.0})]),
               WE=ent([we("01011440", "2", "1")]))
    art = J.build_artifact(b, "2099-01-01T15:00:00+09:00")
    s = art["aki_external_observations"]
    assert art["aki_external_observation_status"]["status"] == "PASS" and len(s) == 2
    assert [x["observed_at"][11:16] for x in s] == ["14:30", "14:45"]
    assert s[0]["going"] == "良" and s[1]["going"] == "稍重"           # 14:40 の変更の前後
    assert s[0]["source_authority"] == "JRAVAN_DATALAB" and s[1]["win_odds"] == {"1": 2.4, "2": 3.1, "3": 9.0}
    assert art["jra_official_market_observation"]["announced"] == "01011445"   # 最新の発表を市場値に
    assert J.verify_artifact_raw(art)[0]


def test_aki_needs_two_announcements_at_interval_and_all_runners():
    one = J.build_artifact(bundle(O1=ent([o1("01011445", {1: 2.0, 2: 3.0, 3: 9.0})])), "2099-01-01T15:00:00+09:00")
    assert "aki_external_observations" not in one
    assert one["aki_external_observation_status"]["reason"] == "NO_SECOND_O1_AT_INTERVAL"
    missing = J.build_artifact(bundle(O1=ent([o1("01011430", {1: 2.0, 2: 3.0}), o1("01011445", {1: 2.0, 2: 3.0, 3: 9.0})])),
                               "2099-01-01T15:00:00+09:00")
    assert "aki_external_observations" not in missing
    assert missing["aki_external_observation_status"]["reason"] == "RUNNER_SET_MISMATCH"


def test_rejects_announcement_after_collection():
    with pytest.raises(J.JravanSourceError, match="ANNOUNCED_AFTER_COLLECTION"):
        J.build_artifact(bundle(O1=ent([o1("01011455", {1: 2.0, 2: 3.0, 3: 9.0})])), "2099-01-01T15:00:00+09:00")


def test_rejects_fixed_record_made_after_target_day():
    past_key = {**KEY, 16: "1201", 12: "2098", 26: "05"}
    late = bytearray(se(1, "2095100001", key=past_key, kubun="7", finish="02")); late[3:11] = b"20990102"
    with pytest.raises(J.JravanSourceError, match="MADE_AFTER_TARGET"):
        J.build_artifact(bundle(PAST_SE=ent([bytes(late)])), "2099-01-01T15:00:00+09:00")


def test_runner_count_must_equal_ra_registered():
    r = bytearray(ra()); r[881:883] = b"04"
    with pytest.raises(J.JravanSourceError, match="SE_COUNT"):
        J.build_artifact(bundle(RA=ent([bytes(r)])), "2099-01-01T15:00:00+09:00")


def test_full_regeneration_detects_any_derived_change():
    import copy
    art = J.build_artifact(bundle(O1=ent([o1("01011430", {1: 2.0, 2: 3.5, 3: 9.9}), o1("01011445", {1: 2.4, 2: 3.1, 3: 9.0})])),
                           "2099-01-01T15:00:00+09:00")
    for path in (("jra_official_horse_history", "runners", "1", "run_count"), ("aki_external_observations", 0, "win_odds", "1"),
                 ("jra_race_context", "distance_m")):
        t = copy.deepcopy(art); node = t
        for k in path[:-1]:
            node = node[k]
        node[path[-1]] = 12345
        ok, errs = J.verify_artifact_raw(t)
        assert not ok and any(e.startswith("REGENERATION_MISMATCH") for e in errs), path


def test_unannounced_initial_we_state_is_before_every_announcement():
    init = rec("WE", 42, {3: "1", 12: "2099", 16: "0101", 20: "06", 22: "01", 24: "01", 26: "00000000", 34: "1",
                          35: "1", 36: "3", 37: "1"})
    b = bundle(O1=ent([o1("01011430", {1: 2.0, 2: 3.5, 3: 9.9}), o1("01011445", {1: 2.4, 2: 3.1, 3: 9.0})]), WE=ent([init]))
    art = J.build_artifact(b, "2099-01-01T15:00:00+09:00")
    assert [x["going"] for x in art["aki_external_observations"]] == ["重", "重"]
    assert J.verify_artifact_raw(art)[0]


def test_malformed_announcement_is_a_source_error_not_a_crash():
    with pytest.raises(J.JravanSourceError, match="ANNOUNCED_INVALID"):
        J.build_artifact(bundle(O1=ent([o1("01019999", {1: 2.0, 2: 3.0, 3: 9.0})])), "2099-01-01T15:00:00+09:00")


def test_regeneration_ignores_gzip_header_os_byte_only():
    import base64, gzip
    art = J.build_artifact(bundle(), "2099-01-01T15:00:00+09:00")
    for s in art["sources"]:   # 別の Python 版で作った gzip（OS 欄だけ違う）を模す
        g = bytearray(base64.b64decode(s["raw_gzip_b64"])); g[9] = 3 if g[9] != 3 else 255
        s["raw_gzip_b64"] = base64.b64encode(bytes(g)).decode()
    assert J.verify_artifact_raw(art)[0]


def hc(hid, date, time, lap, tresen="1", made=None):
    return rec("HC", 60, {3: "1", 4: made or date, 12: tresen, 13: date, 21: time, 25: hid, 35: "0520", 56: lap})


def wc(hid, date, time, lap, tresen="1", made=None):
    return rec("WC", 105, {3: "1", 4: made or date, 12: tresen, 13: date, 21: time, 25: hid, 35: "2", 101: lap})


def test_training_latest_valid_workout_within_60_days_feeds_registered_band():
    import jra_source_to_evidence_features as SF  # noqa: F401  (帯の規則は既存の登録済み関数)
    from jra_evidence_feature_normalizer_production import workout_final_1f_band
    recs = {"HC": ent([hc("2095100001", "20981225", "0700", "121"), hc("2095100001", "20981028", "0700", "110"),
                       hc("2095100002", "20981226", "0710", "000")]),
            "WC": ent([wc("2095100002", "20981220", "0800", "115"), wc("2095100001", "20981218", "0800", "118", tresen="0")])}
    art = J.build_artifact(bundle(**recs), "2099-01-01T15:00:00+09:00")
    assert "jra_registered_common" not in art                          # 選定規則の登録まで指数には渡さない
    assert art["jravan_training_observation"]["status"] == "OBSERVATION_ONLY"
    w = {r["runner_id"]: r for r in art["jravan_training_observation"]["workout"]["runners"]}
    assert set(w) == {"1", "2", "3"}                                  # 全出走馬（ACTIVE）の行
    assert (w["1"]["course"], w["1"]["final1f"]) == ("栗東坂路", 12.1)   # 60 日より前（10/28）は使わない・最新
    assert (w["2"]["course"], w["2"]["final1f"]) == ("栗東CW", 11.5)     # 測定不良（000）は飛ばして次の最新
    assert w["3"]["final1f"] is None                                     # 調教なし
    assert workout_final_1f_band(w["1"]["final1f"], w["1"]["course"]) == "EXCEPTIONAL"
    assert workout_final_1f_band(11.8, "美浦W") == "VERY_STRONG"         # v2（11/15 承認）：美浦W はウッドの閾値（12/17 修復）
    ok, errs = J.verify_artifact_raw(art)
    assert ok, errs


def test_training_on_or_after_race_day_is_rejected():
    with pytest.raises(J.JravanSourceError, match="TRAINING_NOT_BEFORE_TARGET"):
        J.build_artifact(bundle(HC=ent([hc("2095100001", "20990101", "0600", "121")])), "2099-01-01T15:00:00+09:00")
    with pytest.raises(J.JravanSourceError, match="TRAINING_MADE_AFTER_TARGET"):
        J.build_artifact(bundle(HC=ent([hc("2095100001", "20981230", "0600", "121", made="20990102")])), "2099-01-01T15:00:00+09:00")


def test_no_training_records_keeps_previous_artifact_shape():
    a = J.build_artifact(bundle(), "2099-01-01T15:00:00+09:00")
    assert "jra_registered_common" not in a and "jravan_training_observation" not in a


def test_hurdle_past_runs_use_official_surface_representation_r2_and_r1_records_regenerate():
    past_key = {**KEY, 16: "1201", 12: "2098", 26: "05"}
    h = rec("RA", 1272, {3: "7", **past_key, 632: "999", 698: "3000", 706: "52", 874: "1530", 884: "03", 889: "2", 890: "3"})
    b = bundle(PAST_RA=ent([h]))
    art = J.build_artifact(b, "2099-01-01T15:00:00+09:00")
    run = art["jra_official_race_card_detail"]["runners"][0]["recent_runs"][0]
    assert (run["surface"], run["going"]) == ("芝ダ", "稍重/重")
    assert art["jravan_provenance"]["adapter_revision"] == J.ADAPTER_REVISION
    assert J.verify_artifact_raw(art)[0]
    old = J.build_artifact(b, "2099-01-01T15:00:00+09:00", "R1")     # 12/13 以前の記録（R1）は R1 で再生成して一致
    assert old["jra_official_race_card_detail"]["runners"][0]["recent_runs"][0]["surface"] == "障"
    assert "adapter_revision" not in old["jravan_provenance"] and J.verify_artifact_raw(old)[0]


def jc(no, after_code, announced="01011200", before_code="01001"):
    return rec("JC", 161, {3: "1", **KEY, 28: announced, 36: f"{no:02d}", 74: "570", 77: after_code, 82: "変更後騎手",
                           117: "570", 120: before_code, 125: "変更前騎手"})


def tc(after, before="1500", announced="01011100"):
    return rec("TC", 45, {3: "1", **KEY, 28: announced, 36: after, 40: before})


def test_jockey_change_must_be_reflected_in_card():
    ok = J.build_artifact(bundle(SE=ent([se(1, "2095100001", jockey="01002"), se(2, "2095100002"), se(3, "2095100003")]),
                                 JC=ent([jc(1, "01002")])), "2099-01-01T15:00:00+09:00")
    assert ok["jravan_changes"]["jockey"][0]["jockey_code_after"] == "01002" and J.verify_artifact_raw(ok)[0]
    with pytest.raises(J.JravanSourceError, match="JOCKEY_CHANGE_NOT_REFLECTED"):
        J.build_artifact(bundle(JC=ent([jc(1, "01009")])), "2099-01-01T15:00:00+09:00")
    with pytest.raises(J.JravanSourceError, match="ANNOUNCED_AFTER_COLLECTION"):
        J.build_artifact(bundle(JC=ent([jc(1, "01001", announced="01011455")])), "2099-01-01T15:00:00+09:00")
    und = J.build_artifact(bundle(JC=ent([jc(1, "00000")])), "2099-01-01T15:00:00+09:00")
    assert not und["formal_ready"] and "JRAVAN_JOCKEY_UNDECIDED:1" in und["errors"]


def test_post_time_change_must_be_reflected_in_ra():
    art = J.build_artifact(bundle(TC=ent([tc("1530")])), "2099-01-01T15:00:00+09:00")
    assert art["jravan_changes"]["post_time"][0]["post_time_after"] == "1530"
    with pytest.raises(J.JravanSourceError, match="POST_TIME_CHANGE_NOT_REFLECTED"):
        J.build_artifact(bundle(TC=ent([tc("1545")])), "2099-01-01T15:00:00+09:00")


def test_same_day_earlier_final_results_feed_official_shape():
    k1 = {**KEY, 26: "01"}; k2 = {**KEY, 26: "02"}
    ra1 = rec("RA", 1272, {3: "6", **k1, 632: "703", 698: "1800", 706: "23", 874: "1000", 884: "04", 889: "0", 890: "2"})
    ra2 = rec("RA", 1272, {3: "3", **k2, 632: "703", 698: "1200", 706: "10", 874: "1030", 884: "04", 889: "1", 890: "0"})
    se1 = [se(i, f"20951000{i:02d}", key=k1, kubun="6", finish=f"{i:02d}") for i in range(1, 5)]
    se2 = [se(i, f"20951001{i:02d}", key=k2, kubun="3", finish=f"{i:02d}") for i in range(1, 5)]   # 3 着までの途中段階
    art = J.build_artifact(bundle(SD_RA=ent([ra1, ra2]), SD_SE=ent(se1 + se2)), "2099-01-01T15:00:00+09:00")
    sd = art["jra_official_same_day_results"]
    assert list(sd["races"]) == ["1"] and sd["races"]["1"]["race_environment"]["surface"] == "ダート"
    assert [r["finish"] for r in sd["races"]["1"]["runners"]] == [1, 2, 3, 4]
    assert J.verify_artifact_raw(art)[0]
    late = rec("RA", 1272, {3: "6", **KEY, 632: "703", 698: "1800", 706: "23", 874: "1000", 884: "04"})
    with pytest.raises(J.JravanSourceError, match="SAME_DAY_NOT_EARLIER_RACE"):
        J.build_artifact(bundle(SD_RA=ent([late]), SD_SE=ent([])), "2099-01-01T15:00:00+09:00")


def kbid(no, date, course, final1f, tresen="栗", total=None, at="2099-01-01T09:00:00+09:00"):
    return dict(horse_no=no, horse_name=f"テストウマ{no}", date=date, tresen=tresen, course=course, final1f=final1f, total=total, source_id="KEIBABOOK-TEST",
                content_sha256="0" * 64, captured_at=at)


def test_candidate_b_matches_registered_final_workout_one_to_one():
    hcs = [hc("2095100001", "20981226", "0700", "172"), hc("2095100001", "20981226", "0730", "127"),   # 同日 2 本（軽め・追い切り）
           hc("2095100002", "20981227", "0700", "125"), hc("2095100003", "20981225", "0700", "130")]
    ids = [kbid(1, "20981226", "坂", 12.7), kbid(2, "20981227", "坂", 12.9), kbid(3, "20981222", "ＣＷ", 11.5)]
    b = bundle(HC=ent(hcs))
    b["keibabook_final_workouts"] = ids
    art = J.build_artifact(b, "2099-01-01T15:00:00+09:00")
    w = {r["runner_id"]: r for r in art["jra_registered_common"]["workout"]["runners"]}
    assert (w["1"]["match_status"], w["1"]["final1f"], w["1"]["course"]) == ("MATCHED_FINAL1F_ONLY", 12.7, "栗東坂路")
    assert w["2"]["match_status"] == "NO_RECORD" and w["2"]["final1f"] is None   # 終い 1F 不一致：代用しない
    assert w["3"]["match_status"] == "NO_RECORD" and w["3"]["final1f"] is None   # 記録なし：最新で代用しない
    assert set(w) == {"1", "2", "3"} and J.verify_artifact_raw(art)[0]
    late = bundle(HC=ent(hcs)); late["keibabook_final_workouts"] = [kbid(1, "20981226", "坂", 12.7, at="2099-01-01T15:30:00+09:00")]
    with pytest.raises(J.JravanSourceError, match="CAPTURED_AFTER_CUTOFF"):
        J.build_artifact(late, "2099-01-01T15:00:00+09:00")


def test_candidate_b_guards_name_duplicates_and_freeze():
    hcs = [hc("2095100001", "20981226", "0730", "127")]
    b = bundle(HC=ent(hcs)); b["keibabook_final_workouts"] = [dict(kbid(1, "20981226", "坂", 12.7), horse_name="ベツノウマ")]
    w = {r["runner_id"]: r for r in J.build_artifact(b, "2099-01-01T15:00:00+09:00")["jra_registered_common"]["workout"]["runners"]}
    assert w["1"]["match_status"] == "NAME_MISMATCH" and w["1"]["final1f"] is None
    d = bundle(HC=ent(hcs)); d["keibabook_final_workouts"] = [kbid(1, "20981226", "坂", 12.7), kbid(1, "20981226", "坂", 12.7)]
    with pytest.raises(J.JravanSourceError, match="DUPLICATE_IDENTIFICATION"):
        J.build_artifact(d, "2099-01-01T15:00:00+09:00")
    f = bundle(HC=ent(hcs)); f["keibabook_final_workouts"] = [kbid(1, "20981226", "坂", 12.7, at="2099-01-01T14:55:00+09:00")]
    with pytest.raises(J.JravanSourceError, match="CAPTURED_AFTER_CUTOFF"):   # 束の凍結（14:50）より後の取得
        J.build_artifact(f, "2099-01-01T15:00:00+09:00")
    t = bundle(HC=ent(hcs)); t["keibabook_final_workouts"] = [dict(kbid(1, "20981226", "坂", 12.7), total=55.5)]
    w = {r["runner_id"]: r for r in J.build_artifact(t, "2099-01-01T15:00:00+09:00")["jra_registered_common"]["workout"]["runners"]}
    assert w["1"]["match_status"] == "NO_RECORD"   # 坂路の 4F 合計（52.0）と不一致


def test_candidate_b_name_missing_is_not_matched_and_total_checked_is_distinct():
    hcs = [hc("2095100001", "20981226", "0730", "127"), hc("2095100002", "20981226", "0730", "125")]
    b = bundle(HC=ent(hcs))
    b["keibabook_final_workouts"] = [dict(kbid(1, "20981226", "坂", 12.7), horse_name=""), kbid(2, "20981226", "坂", 12.5, total=52.0)]
    w = {r["runner_id"]: r for r in J.build_artifact(b, "2099-01-01T15:00:00+09:00")["jra_registered_common"]["workout"]["runners"]}
    assert w["1"]["match_status"] == "NAME_MISSING" and w["1"]["final1f"] is None
    assert (w["2"]["match_status"], w["2"]["total_checked"]) == ("MATCHED_UNIQUE", True)


def test_venue_codes_match_canonical_resolver():
    """JRA-VAN の場コードの略号は、本番の正準（開催日リゾルバ・正式ランナーの対応表）と同じでなければならない。
    以前は 01=SAP・04=NIG で、新潟は正式ランナーの UNSUPPORTED_JRA_VENUE、札幌は race_id が他の経路と不一致になった。"""
    import jra_race_day_resolver as RD
    import jravan_source as JS
    canon = {"HSN", "NKY", "CHK", "SPP", "NGT", "KKR", "FKS", "HKD", "TKY", "KYO"}  # km-formal-request-runner.yml の許可集合
    for code, (abbr, _ja) in JS.VENUE.items():
        assert abbr in canon, (code, abbr)
    table = next(v for v in vars(RD).values() if isinstance(v, dict) and isinstance(v.get("04"), tuple))
    for code, (abbr, _ja) in JS.VENUE.items():
        assert table[code][0] == abbr, (code, abbr, table[code])


def av(no, announced="01011100"):
    return rec("AV", 78, {3: "1", **KEY, 28: announced, 36: f"{no:02d}", 38: f"テストウマ{no}", 74: "001"})


def test_r3_scratched_runner_leaves_active_universe_but_stays_declared():
    """P0-C 架空レース試験で検出：取消馬（AV）が順位・買い目の母集団に入っていた。R3 から出走する馬の集合から外す。"""
    b = bundle(AV=ent([av(2)]))
    art = J.build_artifact(b, "2099-01-01T15:00:00+09:00")
    assert art["jravan_provenance"]["adapter_revision"] == J.ADAPTER_REVISION
    act = [r["runner_id"] for r in art["jra_official_runner_universe"]["runners"]]
    assert act == ["1", "3"] and art["official_runner_universe"]["universe_type"] == "ACTIVE"
    dec = {r["runner_id"]: r["status"] for r in art["jra_declared_runner_universe"]["runners"]}
    assert dec == {"1": "ACTIVE", "2": "CANCELLED", "3": "ACTIVE"}
    assert {r["runner_id"]: r["status"] for r in art["jra_official_race_card_detail"]["runners"]}["2"] == "CANCELLED"
    assert J.verify_artifact_raw(art)[0]
    # SE の異常区分（取消・除外）も同じ扱い
    se2 = bytearray(se(2, "2095100002")); se2[331:332] = b"1"
    art2 = J.build_artifact(bundle(SE=ent([se(1, "2095100001"), bytes(se2), se(3, "2095100003")])), "2099-01-01T15:00:00+09:00")
    assert [r["runner_id"] for r in art2["jra_official_runner_universe"]["runners"]] == ["1", "3"]


def test_r2_records_regenerate_unchanged_with_scratched_runner_in_universe():
    """R2 以前の記録は記録どおり（取消馬も含む DECLARED のまま）再生成して一致する。"""
    art = J.build_artifact(bundle(AV=ent([av(2)])), "2099-01-01T15:00:00+09:00", "R2")
    assert [r["runner_id"] for r in art["jra_official_runner_universe"]["runners"]] == ["1", "2", "3"]
    assert art["jravan_provenance"]["adapter_revision"] == "R2"
    assert J.verify_artifact_raw(art)[0]


def ks(code, made, wins, kubun="0"):
    """架空の騎手マスタ（KS 1016 桁目から今年の平地成績）。保存キーの違い（抹消区分）だけで同じコードが 2 行ある場合を作る。"""
    return rec("KS", 4173, {3: "1", 4: made, 12: code, 17: kubun, 42: "テスト騎手", 1016: "2099", 1016 + 44: f"{wins:06d}",
                            1016 + 50: "000010"})


def test_r4_person_master_duplicate_uses_latest_made_row():
    """P0 KS・CH 重複プローブで検出：同じコードの 2 行は、束の後ろの行ではなくデータ作成日の最新を使う（R4）。"""
    new, old = ks("01001", "20981230", 7), ks("01001", "20980101", 3, kubun="1")
    b = bundle(KS=ent([new, old]))
    art = J.build_artifact(b, "2099-01-01T15:00:00+09:00", "R4")
    assert art["jravan_provenance"]["adapter_revision"] == "R4"
    pj = art["jra_official_person_stats"]["runners"]["1"]["jockey"]
    assert pj["current_year_flat"]["wins"] == 7
    assert J.verify_artifact_raw(art)[0]
    # 同じ作成日なら後の行（R3 と同じ）
    assert J.latest_person_records([ks("01001", "20980101", 1), ks("01001", "20980101", 2)])[0][1016 + 43:1016 + 49] == b"000002"
    # R3 の記録は記録どおり（後の行が勝つ）再生成して一致する
    art3 = J.build_artifact(b, "2099-01-01T15:00:00+09:00", "R3")
    assert art3["jra_official_person_stats"]["runners"]["1"]["jockey"]["current_year_flat"]["wins"] == 3
    assert J.verify_artifact_raw(art3)[0]


def ch(code, made, wins, kubun="0"):
    """架空の調教師マスタ（CH 705 桁目から今年の平地成績）。"""
    return rec("CH", 3862, {3: "1", 4: made, 12: code, 17: kubun, 42: "テスト調教師", 705: "2099", 705 + 44: f"{wins:06d}",
                            705 + 50: "000010"})


def test_r5_trainer_master_duplicate_uses_latest_made_row_like_jockey():
    """Astra 6.3 監査④：KS だけでなく CH も同じ規則（作成日の最新）で、束の並びに依らない。"""
    new, old = ch("01101", "20981230", 9), ch("01101", "20980101", 2, kubun="1")
    for order in ([new, old], [old, new]):
        art = J.build_artifact(bundle(CH=ent(order)), "2099-01-01T15:00:00+09:00")
        assert art["jravan_provenance"]["adapter_revision"] == J.ADAPTER_REVISION
        assert art["jra_official_person_stats"]["runners"]["1"]["trainer"]["current_year_flat"]["wins"] == 9
        assert J.verify_artifact_raw(art)[0]
    # R3 の記録は束の後ろの行（古い行）のまま再生成して一致する
    art3 = J.build_artifact(bundle(CH=ent([new, old])), "2099-01-01T15:00:00+09:00", "R3")
    assert art3["jra_official_person_stats"]["runners"]["1"]["trainer"]["current_year_flat"]["wins"] == 2
    assert J.verify_artifact_raw(art3)[0]


def test_r5_person_master_made_after_race_day_is_rejected():
    """Astra 6.3 監査①：レース日より後に作られたマスタ行（未来の成績を含みうる）は、選択（latest_person_records）の前に全版で止まる。"""
    fut = ks("01001", "20990102", 7)
    with pytest.raises(J.JravanSourceError, match="JRAVAN_FIXED_RECORD_MADE_AFTER_TARGET:(KS|CH)"):
        J.build_artifact(bundle(KS=ent([fut])), "2099-01-01T15:00:00+09:00")
    with pytest.raises(J.JravanSourceError, match="JRAVAN_FIXED_RECORD_MADE_AFTER_TARGET:(KS|CH)"):
        J.build_artifact(bundle(CH=ent([ch("01101", "20990102", 1)])), "2099-01-01T15:00:00+09:00")
    same_day = ks("01001", "20990101", 7)   # レース当日の作成は可（束の収集は締切前であることを別に確認している）
    assert J.build_artifact(bundle(KS=ent([same_day])), "2099-01-01T15:00:00+09:00")["jra_official_person_stats"]
    for rv in ("R1", "R3", "R4"):   # 古い版でも止まる（選択関数に締切を渡さなくても上流で除外済み）
        with pytest.raises(J.JravanSourceError, match="JRAVAN_FIXED_RECORD_MADE_AFTER_TARGET:KS"):
            J.build_artifact(bundle(KS=ent([fut, ks("01001", "20981230", 3)])), "2099-01-01T15:00:00+09:00", rv)


def test_r5_same_made_duplicates_are_order_independent_and_counted():
    """Astra 6.3 監査②：同じコード・同じ作成日の行は束の並びに依らず同じ行が選ばれ、件数が記録される。"""
    a, b2 = ks("01001", "20981230", 4), ks("01001", "20981230", 6, kubun="1")
    arts = [J.build_artifact(bundle(KS=ent(o)), "2099-01-01T15:00:00+09:00") for o in ([a, b2], [b2, a])]
    w = [x["jra_official_person_stats"]["runners"]["1"]["jockey"]["current_year_flat"]["wins"] for x in arts]
    assert w[0] == w[1]
    assert all(x["jravan_provenance"]["person_master_same_made_conflicts"] == 1 for x in arts)
    assert all(J.verify_artifact_raw(x)[0] for x in arts)
    # R4 は後の行（並びに依存する）＝R4 の記録は R4 のまま再生成する
    r4 = [J.build_artifact(bundle(KS=ent(o)), "2099-01-01T15:00:00+09:00", "R4") for o in ([a, b2], [b2, a])]
    assert [x["jra_official_person_stats"]["runners"]["1"]["jockey"]["current_year_flat"]["wins"] for x in r4] == [6, 4]
    assert all(J.verify_artifact_raw(x)[0] for x in r4)
    assert J.latest_person_records([a, a]) == [a] and J.latest_person_records([a, a], True, True) == ([a], 0)


def test_r5_revision_compared_by_number_not_string():
    """Astra 6.3 監査③：'R10' は 'R4' より後。文字列比較では逆になる。"""
    assert "R10" < "R4" and J.rev_num("R10") > J.rev_num("R4") and J.rev_num("R5") == 5
    for bad in ("", "R", "4", "Rx", None):
        with pytest.raises(J.JravanSourceError):
            J.rev_num(bad)
    # R1〜R4 の記録の再生成は従来どおり一致する（障害・取消・重複の各分岐）
    for rv in ("R1", "R2", "R3", "R4", "R5", "R6", "R7"):
        art = J.build_artifact(bundle(), "2099-01-01T15:00:00+09:00", rv)
        assert J.verify_artifact_raw(art)[0], rv


def test_r5_conflict_count_is_codes_with_differing_rows_on_latest_date():
    """競合の数え方（Astra #749 の提案）：最新の作成日に内容の違う行がある「コード」の数。古い日付どうしの違いは数えない。"""
    import itertools
    o1, o2, new = ks("01001", "20980101", 1), ks("01001", "20980101", 2, kubun="1"), ks("01001", "20981230", 3)
    for perm in itertools.permutations([o1, o2, new]):
        rows, n = J.latest_person_records(list(perm), True, True)
        assert rows == [new] and n == 0
    a, b2 = ks("01001", "20981230", 4), ks("01001", "20981230", 6, kubun="1")
    for perm in itertools.permutations([o1, a, b2]):
        rows, n = J.latest_person_records(list(perm), True, True)
        assert rows == [max(a, b2)] and n == 1


def test_candidate_b_r6_guards_tresen_final1f_and_capture_time():
    """2026-12-17（Astra #751 追加指摘）：R6 以降はトレセン欠損・終い 1F 欠損・調教日より前の取得を照合しない。R5 以前は記録どおり。"""
    hcs = [hc("2095100001", "20981226", "0730", "127", tresen="0"), hc("2095100002", "20981226", "0730", "000"),
           hc("2095100003", "20981226", "0730", "125")]
    ids = [kbid(1, "20981226", "坂", 12.7, tresen=""), kbid(2, "20981226", "坂", None),
           kbid(3, "20981226", "坂", 12.5, at="2098-12-25T21:00:00+09:00")]
    b = bundle(HC=ent(hcs)); b["keibabook_final_workouts"] = ids
    new = {r["runner_id"]: r for r in J.build_artifact(b, "2099-01-01T15:00:00+09:00", revision="R6")
           ["jra_registered_common"]["workout"]["runners"]}
    assert [new[k]["match_status"] for k in "123"] == ["TRESEN_MISSING", "FINAL1F_MISSING", "CAPTURED_BEFORE_WORKOUT"]
    assert all(new[k]["final1f"] is None for k in "123")
    old_art = J.build_artifact(b, "2099-01-01T15:00:00+09:00", revision="R4")
    old = {r["runner_id"]: r for r in old_art["jra_registered_common"]["workout"]["runners"]}
    assert old["1"]["match_status"].startswith("MATCHED") and old["2"]["match_status"].startswith("MATCHED")   # 従来の挙動（記録の再生成用）
    assert J.verify_artifact_raw(old_art)[0]


def test_keibabook_band_js_year_rollover(tmp_path):
    import json, shutil, subprocess
    node = shutil.which("node")
    if not node:
        pytest.skip("node なし")
    js = Path(__file__).resolve().parents[1] / "runtime/capture/keibabook_bands.js"
    prog = (f"global.window={{}};require({json.dumps(str(js))});const f=window.__kmBands;"
            "const mk=(d8,dc)=>f({date8:d8,races:[{id:'x',t:'t',s:[],w:[[1,'A',null,[[dc,12.0]]]]}]})[0].h[0].wspd;"
            "console.log(JSON.stringify([mk('20270105','12/30 美Ｗ'),mk('20261219','12/16 美Ｗ'),mk('20270105','1/07 美Ｗ')]));")
    out = json.loads(subprocess.run([node, "-e", prog], capture_output=True, text=True, check=True).stdout)
    assert out == ["STRONG", "STRONG", None]   # 1 月のレースの 12 月の追い切りを前年として採る。12 月のレースは不変。未来日は採らない
    prog2 = prog.replace("console.log(JSON.stringify([mk('20270105','12/30 美Ｗ'),mk('20261219','12/16 美Ｗ'),mk('20270105','1/07 美Ｗ')]));",
                         "console.log(JSON.stringify([mk('20990105','13/01 美Ｗ'),mk('20990315','2/30 美Ｗ'),mk('20990105','1/00 美Ｗ')]));")
    out2 = json.loads(subprocess.run([node, "-e", prog2], capture_output=True, text=True, check=True).stdout)
    assert out2 == [None, None, None]   # 存在しない月日（Date の繰り上げ）は採らない（Astra #751 の反例）


def test_revision_single_parser_for_adapter_and_match_guard():
    """#747 と #754 の統合（2026-12-21）：版の比較は rev_num の 1 つだけ。表記の揺れは不正（fail-closed）、
    候補 B 照合の検査（R6 以降）も同じ関数で判定する。"""
    assert not hasattr(J, "_rev_number")
    assert [J.rev_num(f"R{i}") for i in (1, 4, 5, 6, 10, 12)] == [1, 4, 5, 6, 10, 12]
    assert J.rev_num(J.ADAPTER_REVISION) == 7 and J.MATCH_GUARD_MIN_REVISION == 6
    for bad in ("R05", "R0", "r5", "R5 ", " R5", "R５", "R+5", "R-1", 5, b"R5"):
        with pytest.raises(J.JravanSourceError):
            J.rev_num(bad)
    # 入口（build_artifact・再生成）でも不正な版は止まる（以前の _rev_number は -1 を返し、照合の検査を黙って飛ばしえた）
    for bad in ("R05", "r6"):
        with pytest.raises(J.JravanSourceError):
            J.build_artifact(bundle(), "2099-01-01T15:00:00+09:00", bad)


# ---- R7：SE のブリンカー区分から馬具申告（2026-12-28 Owner 承認で既定は R7。R6 以前の記録では作らない） ----
def se_b(no, hid, blinker, **kw):
    b = bytearray(se(no, hid, **kw))
    b[294:295] = blinker.encode()
    return bytes(b)


def test_r7_is_default_and_r6_record_does_not_emit_equipment_declarations():
    b = bundle(SE=ent([se_b(1, "2095100001", "1"), se_b(2, "2095100002", "0"), se_b(3, "2095100003", "0")]))
    art = J.build_artifact(b, "2099-01-01T15:00:00+09:00")
    assert J.ADAPTER_REVISION == "R7"
    assert "jra_official_equipment_declarations" in art
    assert J.build_artifact(b, "2099-01-01T15:00:00+09:00", "R7") == art
    old = J.build_artifact(b, "2099-01-01T15:00:00+09:00", "R6")
    assert "jra_official_equipment_declarations" not in old and J.verify_artifact_raw(old)[0]


def test_r7_emits_blinker_declarations_from_se_and_regenerates():
    b = bundle(SE=ent([se_b(1, "2095100001", "1"), se_b(2, "2095100002", "0"), se_b(3, "2095100003", "0")]))
    art = J.build_artifact(b, "2099-01-01T15:00:00+09:00", "R7")
    eq = art["jra_official_equipment_declarations"]
    assert eq["complete"] is True and eq["declared_count"] == 1 and eq["fact_only"] is True
    assert eq["effect_score_authority"] is False and eq["provider"] == J.PROVIDER
    assert eq["runners"]["1"] == {"horse_no": 1, "blinker_declared": True, "state": "DECLARED"}
    assert eq["runners"]["2"]["blinker_declared"] is False and eq["runners"]["2"]["state"] == "NOT_DECLARED_ON_OFFICIAL_CARD"
    assert art["jra_official_equipment_declarations_sha256"] == eq["sha256"]
    ok, errs = J.verify_artifact_raw(art)
    assert ok, errs
    tampered = dict(art, jra_official_equipment_declarations=dict(eq, declared_count=2))
    assert not J.verify_artifact_raw(tampered)[0]


def test_r7_unrecognized_blinker_value_is_unknown_and_incomplete():
    b = bundle(SE=ent([se_b(1, "2095100001", "1"), se_b(2, "2095100002", " "), se_b(3, "2095100003", "9")]))
    eq = J.build_artifact(b, "2099-01-01T15:00:00+09:00", "R7")["jra_official_equipment_declarations"]
    assert eq["complete"] is False
    assert eq["runners"]["2"]["state"] == "UNKNOWN" and eq["runners"]["2"]["blinker_declared"] is None
    assert eq["runners"]["3"]["state"] == "UNKNOWN"


def test_r7_scratched_runner_is_not_in_equipment_declarations():
    b = bundle(SE=ent([se_b(1, "2095100001", "1", abnormal="1"), se_b(2, "2095100002", "0"), se_b(3, "2095100003", "1")]))
    eq = J.build_artifact(b, "2099-01-01T15:00:00+09:00", "R7")["jra_official_equipment_declarations"]
    assert set(eq["runners"]) == {"2", "3"} and eq["declared_count"] == 1 and eq["complete"] is True
