"""Capture explicit frozen handoffs for a draft; grant no original acceptance."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
BASE = ".scratch/sdk-complete-repair-20261128/"
RECORDS = [
    ("I01", "normal/install-readback-r1/SOURCE-FREEZE.json", "bbe364084b415341d5a1c957ca91ff6bf6d8ec43ebd124c75601db1e74e3a25a"),
    ("I02", "normal/install-readback-r1/DELIVERY.md", None),
    ("I03", "normal/install-readback-r1/pair-r2/red/execution-r1/RESULT.json", None),
    ("I04", "normal/install-readback-r1/pair-r2/green/execution-r1/RESULT.json", None),
    ("S01", "su-shared-deadline-r1/final-r1/SOURCE-HANDOFF.json", None),
    ("S02", "su-shared-deadline-r1/HANDOFF-SU-SHARED-DEADLINE.md", None),
    ("S03", "su-shared-deadline-r1/red-r4/RESULT.json", None),
    ("S04", "su-shared-deadline-r1/green-r3/RESULT.json", None),
    ("G01", "registry-lifecycle/RESULT.json", "0d464f79e84b4c2b250b5615650ef172235b3381a55bacdfa0eadce62c481f8d"),
    ("G02", "registry-lifecycle/AUDIT.md", "f350e852893e4d5fc696ad6bdbfa038a2bc3b824ac06faa1ce4f5b61f83974b8"),
    ("G03", "registry-lifecycle/ARTIFACTS.json", "d4a93d7c0a71ea175ee03478b6f961616f79476c5de281bd38efca902023d70e"),
    ("A01", "legacy-abi/SOURCE-FREEZE.json", "4f82721e11d9675d776dcbc144ca07f6774d1687c31156c4af39572b67f3c5ea"),
    ("A02", "legacy-abi/DELIVERY.json", None),
    ("A03", "legacy-abi/DELIVERY.md", None),
    ("A04", "legacy-abi/EXACT-SYMBOL-MAP.json", None),
    ("B01", "build-pairing/formal-normal-audit-r1/RESULT.json", None),
    ("B02", "build-pairing/debug-r3/FROZEN-R2-SOURCE.json", None),
    ("B03", "build-pairing/debug-r3/FROZEN-R2-SOURCE-FILES.json", "a2e3cce4b10996826799fbd5b69cf518683ea36ab389c8f1d0da413cbf63a76b"),
    ("T01", "ab/source-support-implementation-20261128/RESULT.json", "0427c357f71505188ae54578c289e8e2324ec6bf9f71fe6efeaffaa5f45c6e3a"),
    ("T02", "ab/source-support-implementation-20261128/green-boundaries/support-report.json", "6543919bd60a6607df4b6e7539be837e9aae69536abedfb0a9833c79ab3885c6"),
    ("T05", "ab/source-carrier-20261128/SOURCE-STORAGE-r2.json", "62fd2cde2f0f7e559fee8fac1018b88c5179e92fd8eb3ef4e81d68904887dc19"),
    ("U01", "ui/PRODUCT-OBSERVATION-r2.json", "2185f6f70952091a898942b95445dace16aaf182d422b62233c784bac64d32b1"),
    ("U02", "ui/PRODUCT-OBSERVATION-r3.json", "eef949eabed9199a1a70567977633056ad26aae79bfa274d12cd84e755cd288a"),
    ("U03", "ui/source-r5/SOURCE-CHECKPOINT.json", "c2a49ef87fbdcc02181846d024ec87d5e69e99e8658f731a12803525d6140134"),
    ("U04", "ui/UI-CONTINUATION-r5.md", "133a6f8b433b09dbe4915d4e6e160f4cf4dc77440b58adc00d0ee59b39f8da3a"),
    ("U06", "ui/source-r5/UI-OVERLAY.json", "29008b9e94a6432d51b74ac02923cb99e8614f52bb95bf008f4faf53136b581e"),
    ("C01", "authorization-detail/SOURCE-FREEZE.json", "5d7f724401f3f51658758d99626d3d930d5b5d1e4e41caed8903f9bf51b72121"),
    ("C02", "authorization-detail/STAGE-AUDIT.json", None),
    ("C03", "authorization-detail/EVIDENCE-INDEX-before-green.json", None),
    ("C04", "authorization-detail/red-r4-fixture/RESULT.json", "fd7cdd4b4d2913577cc78612b4d80c906a88e7139a93d6c37ffc7879502c36e7"),
    ("C05", "authorization-detail/snapshot-detailed-red-r1/RESULT.json", "151037533031529c6ef1caf46c9e8f0d36fa218806e824e67dad989362ac45c4"),
    ("M01", "root-return/mode-status-read-r1/SOURCE-FREEZE.json", "0fff787d7cb04befa6ba6f047c01096e8ae9df249d8505405f5d7eeb852d7623"),
    ("M02", "root-return/mode-status-read-r1/PAIRING.json", "edc9b2f39e08e103607b612646748f98deef0ea6b9d499c0375655eeb41b2722"),
    ("M03", "root-return/mode-status-read-r1/RED-FREEZE-r3.json", "af5b537c00ec1702c1d1b8f202bd2ff82935701dcc74a4be77f5db80f5dfe0a5"),
    ("M04", "root-return/mode-status-read-r1/GREEN-FREEZE-r2.json", "ecabfe448ee3f80554b9b0852c21fb6ba9a65626ac6fa734dbad33412364ff08"),
    ("J01", "uid-native-delivery/delivery-r1/SOURCE-FREEZE.json", "deb54b2bef16a6fe6f911acb0bae0fa1f9f38969da351ae57de0bb93595ded13"),
    ("J02", "uid-native-delivery/worker-read-result-red-r1/RESULT.json", None),
    ("J03", "uid-native-delivery/worker-read-result-green-r4/RESULT.json", None),
    ("J04", "uid-native-delivery/request-read-result-red-r1/receipt.json", None),
    ("J05", "uid-native-delivery/request-read-result-green-r1/receipt.json", None),
    ("J06", "uid-native-delivery/ndk-r1/RESULT.json", None),
    ("J07", "uid-native-delivery/manifest-pairing-r1/RESULT.json", None),
    ("J08", "uid-native-delivery/worker-read-result-red-r1/run.log", None),
    ("J09", "uid-native-delivery/worker-read-result-green-r4/run.log", None),
    ("J10", "uid-native-delivery/request-read-result-green-r1/transport.log", None),
    ("J11", "uid-native-delivery/request-read-result-green-r1/fork.log", None),
    ("R01", "manager-su-detail-r1/EXECUTION-CHECKPOINT-before-final-green.json", "5fcab8e2f02a048eca19f228a451feb143c95a313acfe77b962c901928866624"),
    ("R02", "manager-su-detail-r1/UNIFIED-GREEN-INPUTS-r1.json", "3e563707d752623d8b4222b2f3fa9a3644720f89414eb24faeb605fc3c1f557a"),
    ("R03", "manager-su-detail-r1/RESUME-INTEGRITY-r1.json", "e0f3b5a44605532b6b8ccdd3c2112c17895e54c4e396e22dd1230cf288c1c015"),
    ("H01", "identity-lifecycle/health-detail-followup-r3/DELIVERY-r3.md", None),
    ("H02", "identity-lifecycle/health-detail-followup-r3/OWNED-FROZEN-INPUTS.json", None),
    ("H03", "identity-lifecycle/health-detail-followup-r3/PAIRING-AUDIT-r3.json", None),
    ("H04", "identity-lifecycle/health-detail-followup-r3/green-r2/RESULT.json", None),
    ("H05", "identity-lifecycle/health-detail-followup-r3/red-r2/RESULT.json", None),
    ("H06", "identity-lifecycle/health-detail-followup-r3/RELATED-ORIGINAL-IDS-r3.json", None),
    ("K01", "identity-lifecycle/root-authorization-consumers-r1/red-r2/RESULT.json", "0e47a56cece9a5b0372795e057f03de37f014a062d2eb0b2802598cc02bb81e7"),
    ("K02", "identity-lifecycle/root-authorization-consumers-r1/red-r2/junit.log", "116a2cb6768224c90954e60efb66f7951c9390ad96a9b6187e512adaf2fab59a"),
    ("K03", "identity-lifecycle/root-authorization-consumers-r1/RELATED-ORIGINAL-ITEMS.jsonl", "5e713c12a35b5aa5512cd830a7d0991ece73c3ed0248878f4a30ce46f6c653e7"),
]
PUBLIC_RECORDS = [
    ("U05", "docs/sdk-repair-20261128/execution-20261128/ui/UI-PAIRING-AUDIT-20261128.md", "811f01cf96d104e5d0665d3aab3c2ac8ba84f35fd81bdcc105b68887e32c872e"),
    ("T03", "docs/sdk-repair-20261128/execution-20261128/ab/TRUE-BOOT-SOURCE-SUPPORT-EXPORT-20261128.md", "cf642c96952519b3d824cdba79f7add191c26959d21555a3848a8849a815c8aa"),
    ("T04", "docs/sdk-repair-20261128/execution-20261128/ab/TRUE-BOOT-SOURCE-STORAGE-20261128.md", "05ebe60622017587390b61187386162af03c512600b055f9bf327b095ea31bc1"),
]


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def file_record(path, raw):
    return {"path": path.as_posix(), "bytes": len(raw), "sha256": sha(raw)}


def main():
    now = datetime.now(timezone.utc)
    capture = ROOT / BASE / "requirements" / ("r4-draft-" + now.strftime("%Y%m%dT%H%M%S%fZ"))
    capture.mkdir(parents=True)
    previous = OUT / "CONTINUATION-DRAFT-REFERENCES-r4.json"
    previous_record = None
    previous_refs = {}
    if previous.exists():
        raw = previous.read_bytes()
        previous_refs = {r["id"]: r for r in json.loads(raw.decode("utf-8-sig"))["references"]}
        saved = capture / "previous-reference-index.json"
        saved.write_bytes(raw)
        previous_record = file_record(saved, raw)
    additions = json.loads((OUT / "CONTINUATION-DRAFT-ADDITIONS-r4.json").read_text(encoding="utf-8-sig"))
    selected = [(k, BASE + p, e) for k, p, e in RECORDS] + PUBLIC_RECORDS
    selected += [(r["id"], r["path"], r.get("sha256")) for r in additions["references"]]
    assert len({r[0] for r in selected}) == len(selected)
    assert set(previous_refs) <= {r[0] for r in selected}, "Do not discard a previously captured reference"
    records = []
    for key, relative, expected in selected:
        path = ROOT / relative
        prior = previous_refs.get(key)
        if prior is not None:
            assert Path(prior["path"]) == path, ("reused_id_for_another_path", key)
            raw = Path(prior["capturedCopy"]["path"]).read_bytes()
            assert sha(raw) == prior["sha256"] == prior["capturedCopy"]["sha256"], key
            assert len(raw) == prior["bytes"] == prior["capturedCopy"]["bytes"], key
        else:
            raw = path.read_bytes()
        assert expected is None or sha(raw) == expected, (key, relative, sha(raw), expected)
        saved = capture / "references" / (key + "-" + path.name)
        saved.parent.mkdir(exist_ok=True)
        saved.write_bytes(raw)
        live_raw = path.read_bytes() if path.is_file() else None
        if prior is None:
            assert live_raw == raw, ("changed_during_capture", relative)
        records.append({"id": key, **file_record(path, raw), "capturedCopy": file_record(saved, raw),
                        "reusedFrozenReference": prior is not None,
                        "previousCapturedCopy": prior["capturedCopy"] if prior is not None else None,
                        "liveAtCapture": file_record(path, live_raw) if live_raw is not None else None,
                        "liveMatchesFrozen": live_raw is not None and sha(live_raw) == sha(raw),
                        "qualifiesFullOriginalItem": False})
    ledger = ROOT / "docs/sdk-repair-20261128/execution-20261128/requirements/REQUIREMENTS-EXECUTION.jsonl"
    rows = [json.loads(line) for line in ledger.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
    assert len(rows) == 465 and all(row["currentExecution"]["status"] == "NOT_RUN" for row in rows)
    result = {"schema": "maplesu-continuation-draft-references/1", "recordedUtc": now.isoformat(),
              "status": "DRAFT_RELEASE_NOT_COMPLETED", "releaseArtifactsFrozen": False,
              "finalDeviceAcceptanceFrozen": False, "fullOriginalItemCount": len(rows),
              "fullOriginalItemsAccepted": 0, "scope": "Explicit frozen local source/host handoffs; no product or original-ID acceptance.",
              "reusePolicy": "Existing IDs retain the previously captured bytes and SHA. New stages use new IDs; live drift is recorded separately.",
              "previousReferenceIndex": previous_record, "references": records}
    encoded = (json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    previous.write_bytes(encoded)
    (capture / "REFERENCE-INDEX.json").write_bytes(encoded)
    print(json.dumps({"path": str(previous), "sha256": sha(encoded), "references": len(records),
                      "capture": str(capture), "fullOriginalItemsAccepted": 0}))


if __name__ == "__main__":
    main()
