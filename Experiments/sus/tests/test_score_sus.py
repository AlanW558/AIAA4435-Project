"""Isolated engineering fixtures; these are not participant data."""
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("score_sus", ROOT / "score_sus.py")
sus = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sus)


def fixture(score=50, person="TEST_ONLY_1"):
    data = json.loads((ROOT / "blank" / "slot_01.json").read_text())
    data.update(participant_namespace="engineering-test-fixture", participant_id=person,
                assessment_session_id=f"test-assessment-{person}", exposure_session_id=f"test-exposure-{person}",
                system_version={"application": "test", "backend": "test", "model": "test"},
                configuration_ref="test-config", device={"platform": "vr_headset", "model": "TEST_ONLY"},
                prior_exposure={"status": "unknown", "description": "Test fixture only"},
                status="final", saved_at="2000-01-01T01:10:00+00:00", submitted_at="2000-01-01T01:10:00+00:00")
    data["exposure"] = {"kind": "actual_vr", "strategy": "S", "interaction_performed": True,
                        "started_at": "2000-01-01T01:00:00+00:00", "ended_at": "2000-01-01T01:05:00+00:00",
                        "duration_seconds": 300, "actual_functions": ["test-function"],
                        "help": [], "technical_faults": [], "pauses": [], "ended_early": False, "end_reason": None}
    if score == 50:
        data["answers"] = {key: 3 for key in sus.ITEMS}
    elif score in (0, 100):
        data["answers"] = {key: (5 if (i % 2 == 1) == (score == 100) else 1)
                           for i, key in enumerate(sus.ITEMS, 1)}
    else:
        raise ValueError("test endpoints only")
    return data


class ScoringTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="sus-test-")
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def write(self, data, name="test.json"):
        path = self.root / name
        path.write_text(json.dumps(data))
        return path

    def test_endpoints_and_midpoint(self):
        for score in (0, 50, 100):
            with self.subTest(score=score):
                self.assertEqual(score, sus.score_answers(fixture(score)["answers"]))

    def test_invalid_answers_never_imputed(self):
        for value in (None, True, False, 0, 6, 3.0, "3"):
            with self.subTest(value=repr(value)):
                data = fixture()
                data["answers"]["SUS01"] = value
                with self.assertRaises(ValueError):
                    sus.score_answers(data["answers"])
                report = sus.aggregate([self.write(data)])
                self.assertEqual(report["summary"]["n_valid"], 0)
                self.assertIsNone(report["records"][0]["score"])

    def test_missing_or_extra_item(self):
        for remove in (True, False):
            data = fixture()
            if remove:
                del data["answers"]["SUS10"]
            else:
                data["answers"]["SUS11"] = 3
            self.assertTrue(sus.validate_final(data))

    def test_complete_draft_is_not_scored(self):
        data = fixture()
        data["status"] = "draft"
        report = sus.aggregate([self.write(data)])
        self.assertEqual(report["summary"]["n_draft"], 1)
        self.assertIsNone(report["records"][0]["score"])

    def test_blank_slots_remain_unassigned_and_unscored(self):
        paths = sorted((ROOT / "blank").glob("slot_*.json"))
        self.assertEqual(len(paths), 4)
        for path in paths:
            data = json.loads(path.read_text())
            for key in ("participant_id", "participant_namespace", "assessment_session_id", "exposure_session_id", "exposure"):
                self.assertIsNone(data[key])
            self.assertTrue(all(v is None for v in data["answers"].values()))
        report = sus.aggregate(paths)
        self.assertEqual(report["summary"]["n_draft"], 4)
        self.assertEqual(report["summary"]["n_valid"], 0)
        for key in ("mean", "median", "sample_sd", "range", "min", "max"):
            self.assertIsNone(report["summary"][key])
        self.assertTrue(all(r["score"] is None for r in report["records"]))

    def test_missing_provenance_blocks_final(self):
        for key in ("participant_id", "participant_namespace", "assessment_session_id", "exposure_session_id", "system_version", "configuration_ref", "device", "exposure", "prior_exposure", "submitted_at"):
            with self.subTest(key=key):
                data = fixture()
                data[key] = None
                self.assertTrue(sus.validate_final(data))

    def test_demo_or_desktop_is_not_vr_exposure(self):
        data = fixture()
        data["exposure"]["kind"] = "demo_viewing"
        self.assertTrue(sus.validate_final(data))
        data = fixture()
        data["device"]["platform"] = "desktop"
        self.assertTrue(sus.validate_final(data))

    def test_timestamps_and_duration_checked(self):
        for key, value in (("ended_at", "2000-01-01T00:00:00Z"), ("started_at", "2000-01-01T01:00:00"), ("duration_seconds", True), ("duration_seconds", 999)):
            data = fixture()
            data["exposure"][key] = value
            self.assertTrue(sus.validate_final(data))

    def test_low_score_fault_and_early_end_stay_valid(self):
        data = fixture(0)
        data["exposure"].update(technical_faults=["TEST_ONLY playback fault"], ended_early=True,
                                end_reason="TEST_ONLY participant stopped")
        report = sus.aggregate([self.write(data)])
        self.assertEqual(report["summary"]["n_valid"], 1)
        self.assertEqual(report["records"][0]["score"], 0)

    def test_repeat_export_counted_once_with_hashes(self):
        data = fixture()
        first = self.write(data, "a.json")
        data["saved_at"] = "2000-01-02T00:00:00Z"
        second = self.write(data, "b.json")
        report = sus.aggregate([first, second])
        self.assertEqual(report["summary"]["n_valid"], 1)
        self.assertEqual(report["summary"]["n_duplicate"], 1)
        self.assertEqual(report["records"][0]["source_sha256"], hashlib.sha256(first.read_bytes()).hexdigest())

    def test_conflicting_answers_require_review(self):
        a, b = fixture(0), fixture(100)
        report = sus.aggregate([self.write(a, "a.json"), self.write(b, "b.json")])
        self.assertEqual(report["summary"]["n_review_required"], 2)
        self.assertEqual(report["summary"]["n_valid"], 0)

    def test_same_person_multiple_sessions_not_averaged(self):
        a, b = fixture(), fixture()
        b["assessment_session_id"] = "another-assessment"
        b["exposure_session_id"] = "another-exposure"
        report = sus.aggregate([self.write(a, "a.json"), self.write(b, "b.json")])
        self.assertEqual(report["summary"]["n_review_required"], 2)
        self.assertIsNone(report["summary"]["mean"])

    def test_session_identity_collision_requires_review(self):
        a, b = fixture(person="A"), fixture(person="B")
        b["exposure_session_id"] = a["exposure_session_id"]
        report = sus.aggregate([self.write(a, "a.json"), self.write(b, "b.json")])
        self.assertEqual(report["summary"]["n_review_required"], 2)

    def test_namespace_not_implicitly_paired(self):
        a, b = fixture(), fixture()
        b["participant_namespace"] = "different-confirmed-sample"
        report = sus.aggregate([self.write(a, "a.json"), self.write(b, "b.json")])
        self.assertEqual(report["summary"]["n_valid"], 2)

    def test_malformed_session_does_not_crash(self):
        data = fixture()
        data["assessment_session_id"] = []
        report = sus.aggregate([self.write(data)])
        self.assertEqual(report["summary"]["n_invalid"], 1)

    def test_stored_score_and_correction_require_check(self):
        data = fixture()
        data["score"] = 99
        self.assertTrue(sus.validate_final(data))
        data = fixture()
        data["supersedes_source_sha256"] = "0" * 64
        self.assertTrue(sus.validate_final(data))

    def test_descriptive_statistics(self):
        files = [self.write(fixture(score, f"P{i}"), f"test_{i}.json") for i, score in enumerate((0, 50, 100))]
        summary = sus.aggregate(files)["summary"]
        self.assertEqual(summary["n_valid"], 3)
        self.assertEqual(summary["mean"], 50)
        self.assertEqual(summary["sample_sd"], 50)
        self.assertEqual(summary["median"], 50)
        self.assertEqual(summary["range"], [0, 100])

    def test_invalid_json_and_duplicate_keys(self):
        for raw in ('not json', '{"status":"draft","status":"final"}', '{"value":NaN}', '[]'):
            path = self.root / "invalid.json"
            path.write_text(raw)
            report = sus.aggregate([path])
            self.assertEqual(report["summary"]["n_invalid"], 1)

    def test_cli_preserves_existing_report(self):
        with self.assertRaises(SystemExit) as caught:
            sus.main(["--input", str(ROOT / "blank" / "slot_01.json"), "--output", str(self.root)])
        self.assertEqual(caught.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
