"""Unified appearance execution, keeping dialogue state and reveal isolation."""
from copy import deepcopy
from pathlib import Path
import sys
import tempfile
import time
import unittest
import uuid

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from core import APIError
from tutor_session import TutorSessions
from tutor_comparison_service import TutorComparisons
from tutor_state import DEFAULT_SETTINGS
from test_tutor_generation import GenerationFixture
from test_tutor_multidomain import proposal
from unity_appearance_comparison_fixture_server import AppearanceComparisonFixture


class AppearanceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.model = GenerationFixture()
        self.app = TutorSessions(self.model, self.temp.name)

    def tearDown(self): self.temp.cleanup()

    def change(self, view, op="request", **data):
        return self.app.mutate(view["session_id"], op, {"request_id": uuid.uuid4().hex, "expected_revision": view["revision"], **data})

    def ask(self, view, patch):
        self.model.raw = proposal(patch)
        return self.change(view, query="Public appearance request")

    def test_outfit_change_preserves_colour_accessory_scale_and_dialogue(self):
        start = {**DEFAULT_SETTINGS, "jacket_color": "purple", "scale": .95, "tone": "friendly", "speech_rate": 1.08, "voice": "voice_a"}
        view = self.ask(self.app.create({"settings": start}), {"outfit": "sport"})
        self.assertEqual(view["settings"], {**start, "outfit": "sport"})
        self.assertEqual(view["changes"][-1]["patch"], {"outfit": "sport"})

    def prepared_colour_history(self, condition="A"):
        view = self.app.create({"condition": condition, "settings": {
            **DEFAULT_SETTINGS, "jacket_color": "blue", "accessory": "none"}})
        session = self.app.get(view["session_id"])
        for patch in ({"jacket_color": "purple"}, {"jacket_color": "green"}, {"accessory": "hat"}):
            session.state.commit(patch, expected_revision=session.state.snapshot()["revision"],
                                 source="request", query="Supplied demonstration change.")
        session.state.capture_task_start()
        return self.app.view(session)

    def test_preparation_before_state_remains_public_history_not_task_start(self):
        view = self.prepared_colour_history()
        self.model.raw = proposal({"jacket_color": "purple"}, preserved=["accessory"])
        self.change(view, query="Return to the previous colour and keep the hat.")
        context = self.model.contexts[-1]
        self.assertEqual(context["task_start_settings"]["jacket_color"], "green")
        self.assertEqual(context["change_history"][0]["before"]["jacket_color"], "blue")
        self.assertEqual(context["change_history"][1]["before"]["jacket_color"], "purple")
        self.assertEqual(context["settings"]["accessory"], "hat")
        self.assertNotIn("task_goal", context)

    def test_explicit_correction_can_choose_history_or_new_value_without_reasking(self):
        # A provider fixture verifies application of a resolved answer, not live
        # language accuracy. The live resolver must separately pass this case.
        for colour in ("blue", "red"):
            with self.subTest(colour=colour):
                view = self.prepared_colour_history()
                baseline = deepcopy(view["settings"])
                self.model.raw = proposal({"jacket_color": "purple"}, preserved=["accessory"])
                view = self.change(view, query="Return to the previous colour and keep the hat.")
                self.assertEqual(view["decision"], "ASK")
                before_calls = len(self.model.calls)
                self.model.resolved = proposal({"jacket_color": colour})
                full = f"I meant the {colour} from the beginning, not purple. Keep the hat and everything else."
                view = self.change(view, "answer", question_id=view["question"]["question_id"],
                                   option_id="other", free_text=full)
                self.assertEqual(view["decision"], "ACT")
                self.assertEqual(view["settings"], {**baseline, "jacket_color": colour})
                self.assertIsNone(view["question"])
                self.assertEqual(self.model.calls[before_calls:], ["resolve"])
                context = self.model.contexts[-1]
                self.assertEqual(context["clarification_resolution"]["answer"], full)
                self.assertEqual(context["clarification_resolution"]["preserved_fields"], ["accessory"])

    def test_latest_colour_resolution_cannot_drop_original_hat_constraint(self):
        view = self.prepared_colour_history()
        self.model.raw = proposal({"jacket_color": "purple"}, preserved=["accessory"])
        view = self.change(view, query="Return to the previous colour and keep the hat.")
        self.model.resolved = proposal({"jacket_color": "blue", "accessory": "none"})
        with self.assertRaises(APIError):
            self.change(view, "answer", question_id=view["question"]["question_id"], option_id="other",
                        free_text="I meant blue. Keep the hat.")
        self.assertEqual(self.app.view(self.app.get(view["session_id"])), view)

    def test_grounded_previous_colour_does_not_force_selective_to_ask(self):
        view = self.prepared_colour_history("S")
        baseline = deepcopy(view["settings"])
        self.model.raw = proposal({"jacket_color": "purple"}, preserved=["accessory"])
        view = self.change(view, query="Return to the previous colour and keep the hat.")
        self.assertEqual(view["decision"], "ACT")
        self.assertEqual(view["settings"], {**baseline, "jacket_color": "purple"})

    def test_genuinely_ambiguous_earlier_colour_still_asks_selective(self):
        view = self.prepared_colour_history("S")
        baseline = deepcopy(view["settings"])
        self.model.raw = proposal({"jacket_color": "blue"}, {"jacket_color": "purple"},
                                  preserved=["accessory"])
        self.model.raw["proposal"]["unresolved_references"] = ["earlier colour"]
        self.model.raw["proposal"]["ambiguities"] = [{"kind": "reference", "fields": ["jacket_color"],
                                                       "evidence": "an earlier colour"}]
        view = self.change(view, query="Use an earlier colour and keep the hat.")
        self.assertEqual((view["decision"], view["reason"]), ("ASK", "R1_REFERENCE"))
        self.assertEqual(view["settings"], baseline)

    def test_bare_earlier_with_multiple_public_values_recovers_omitted_ambiguity(self):
        # Regression for the actual v10 live output: one purple candidate, no
        # ambiguity, despite an unqualified earlier reference with two referents.
        for query in ("Go back to that earlier jacket colour, but keep the hat.",
                      "Can you go back to that earlier color, but keep the hat?",
                      "Could you please return to an earlier color and keep the hat?",
                      "Restore the earlier outfit colour. Keep the hat."):
            with self.subTest(query=query):
                view = self.prepared_colour_history("S")
                baseline = deepcopy(view["settings"])
                self.model.raw = proposal({"jacket_color": "purple"}, preserved=["accessory"])
                view = self.change(view, query=query)
                self.assertEqual((view["decision"], view["reason"]), ("ASK", "R1_REFERENCE"))
                self.assertEqual(view["settings"], baseline)
                options = [option for option in view["question"]["options"] if option["id"] not in ("other", "cancel")]
                self.assertEqual(len(options), 1)  # No invented 'correct' alternative.
                index = self.model.contexts[-1]["field_history"]["jacket_color"]
                self.assertEqual(index, {"earliest_supplied_value": "blue", "previous_value": "purple",
                                         "earlier_distinct_values": ["blue", "purple"]})

    def test_bare_earlier_guard_preserves_explicit_or_qualified_choices(self):
        queries = ("Return to the previous colour and keep the hat.",
                   "Undo the last jacket colour change, but keep the hat.",
                   "Use the first jacket colour shown in the history.",
                   "Return to that earlier purple jacket colour, but keep the hat.",
                   "Return to the earlier jacket colour from before I asked for green.",
                   "Return to the earlier jacket colour, purple, and keep the hat.",
                   "Return to that earlier jacket colour. I mean purple.",
                   "Return to that earlier jacket colour, but keep the hat and use purple.",
                   "Return to that earlier jacket colour, but keep the hat while making the jacket purple.",
                   "Do not return to that earlier jacket colour; choose purple.",
                   "Earlier I chose blue. Now make it purple.")
        for query in queries:
            with self.subTest(query=query):
                view = self.prepared_colour_history("S")
                self.model.raw = proposal({"jacket_color": "purple"}, preserved=["accessory"])
                view = self.change(view, query=query)
                self.assertEqual(view["decision"], "ACT")

    def test_bare_earlier_with_one_historical_value_does_not_force_ask(self):
        view = self.app.create({"condition": "S"})
        state = self.app.get(view["session_id"]).state
        state.commit({"jacket_color": "green"}, expected_revision=state.snapshot()["revision"], source="request")
        state.capture_task_start()
        view = self.app.view(self.app.get(view["session_id"]))
        self.model.raw = proposal({"jacket_color": "blue"})
        view = self.change(view, query="Go back to that earlier jacket colour.")
        self.assertEqual(view["decision"], "ACT")

    def test_earlier_reference_guard_does_not_turn_quoted_chat_into_tailoring(self):
        view = self.prepared_colour_history("S")
        self.model.raw = {"kind": "chat", "scope": "none", "conversation_query": "",
                          "requested_fields": [], "proposal": None, "clarification": None}
        view = self.change(view, query='What does "return to the earlier colour" mean?')
        self.assertEqual(view["decision"], "CHAT_QUEUED")
        self.assertIsNone(view["question"])

    def test_earlier_reference_guard_uses_only_the_requested_fields_history(self):
        view = self.prepared_colour_history("S")
        state = self.app.get(view["session_id"]).state
        for outfit in ("sport", "suit"):
            state.commit({"outfit": outfit}, expected_revision=state.snapshot()["revision"], source="request")
        state.capture_task_start()
        view = self.app.view(self.app.get(view["session_id"]))
        # Only sportswear differs from the current outfit in public history;
        # multiple old colours cannot add uncertainty about this outfit choice.
        self.model.raw = proposal({"outfit": "sport"})
        view = self.change(view, query="Return to the earlier outfit.")
        self.assertEqual(view["decision"], "ACT")

    def test_reference_index_and_guard_also_work_for_dialogue_numeric_fields(self):
        view = self.app.create({"condition": "S"})
        state = self.app.get(view["session_id"]).state
        for pace in (.8, 1.2):
            state.commit({"speech_rate": pace}, expected_revision=state.snapshot()["revision"], source="request")
        state.capture_task_start()
        view = self.app.view(self.app.get(view["session_id"]))
        self.model.raw = proposal({"speech_rate": .8})
        view = self.change(view, query="Please return to that earlier speaking speed.")
        self.assertEqual((view["decision"], view["reason"]), ("ASK", "R1_REFERENCE"))
        self.assertEqual(self.model.contexts[-1]["field_history"]["speech_rate"]["earlier_distinct_values"], [1.0, .8])

    def test_unnamed_unresolved_history_cannot_commit_a_guessed_colour(self):
        view = self.prepared_colour_history()
        self.model.raw = proposal({"jacket_color": "purple"}, preserved=["accessory"])
        view = self.change(view, query="Return to the previous colour and keep the hat.")
        self.model.resolved = proposal({"jacket_color": "blue"})
        self.model.resolved["proposal"]["unresolved_references"] = ["Unidentified earlier occasion"]
        after = self.change(view, "answer", question_id=view["question"]["question_id"],
                            option_id="other", free_text="The one from that other time.")
        self.assertEqual(after["decision"], "UNRESOLVED")
        self.assertEqual(after["settings"], view["settings"])
        self.assertEqual(after["question"], view["question"])

    def test_accessories_are_replaced_not_stacked(self):
        view = self.ask(self.app.create({}), {"accessory": "hat"})
        self.assertEqual(view["settings"]["accessory"], "hat")
        self.assertEqual(view["changes"][-1]["before"]["accessory"], "glasses")

    def test_avatar_replacement_and_whole_undo_keep_dialogue(self):
        start = {**DEFAULT_SETTINGS, "tone": "encouraging", "reply_length": "brief", "speech_rate": .9, "voice": "voice_b"}
        view = self.ask(self.app.create({"settings": start}), {"avatar_id": "nailong"})
        self.assertEqual(view["settings"], {**start, "avatar_id": "nailong", "outfit": "none", "jacket_color": "yellow", "accessory": "none"})
        view = self.change(view, "undo", field="all")
        self.assertEqual(view["settings"], start)

    def test_invalid_partial_avatar_undo_is_atomic(self):
        view = self.app.create({"settings": {**DEFAULT_SETTINGS, "avatar_id": "nailong", "outfit": "none"}})
        view = self.ask(view, {"avatar_id": "liang"})
        with self.assertRaises(APIError): self.change(view, "undo", field="avatar_id")
        self.assertEqual(self.app.view(self.app.get(view["session_id"])), view)
        view = self.change(view, "undo", field="all")
        self.assertEqual((view["settings"]["avatar_id"], view["settings"]["outfit"]), ("nailong", "none"))

    def test_scoped_undo_preserves_newer_appearance_and_dialogue(self):
        view = self.ask(self.app.create({}), {"jacket_color": "green", "outfit": "sport"})
        view = self.ask(view, {"scale": 1.05, "tone": "friendly"})
        view = self.change(view, "undo", field="jacket_color")
        self.assertEqual(view["settings"], {**DEFAULT_SETTINGS, "outfit": "sport", "scale": 1.05, "tone": "friendly"})

    def test_avatar_keep_constraints_survive_clarification(self):
        self.model.raw = proposal({"avatar_id": "nailong"}, preserved=["jacket_color", "accessory"])
        view = self.change(self.app.create({"condition": "A"}), query="Nailong, keep colour and glasses")
        self.assertEqual(view["settings"], DEFAULT_SETTINGS)
        self.assertIn("Colour: Blue", view["question"]["options"][0]["label"])
        view = self.change(view, "answer", question_id=view["question"]["question_id"], option_id="c1")
        self.assertEqual((view["settings"]["avatar_id"], view["settings"]["jacket_color"], view["settings"]["accessory"]), ("nailong", "blue", "glasses"))

    def test_invalid_outfit_or_temporary_appearance_cannot_partially_apply_tone(self):
        for raw in (proposal({"avatar_id": "nailong", "outfit": "suit", "tone": "friendly"}),
                    proposal({"jacket_color": "green", "tone": "friendly"}, scope="turn")):
            self.model.raw = raw
            view = self.app.create({})
            with self.assertRaises(APIError): self.change(view, query="Invalid appearance request")
            self.assertEqual(self.app.view(self.app.get(view["session_id"])), view)

    def test_no_appearance_control_api_is_added(self):
        view = self.app.create({})
        with self.assertRaises(APIError): self.change(view, "settings", patch={"jacket_color": "green"})
        self.assertEqual(self.app.view(self.app.get(view["session_id"])), view)

    def test_cancel_appearance_mixed_request_keeps_original_settings(self):
        self.model.raw = proposal({"outfit": "sport"})
        self.model.raw.update(kind="mixed", conversation_query="What is recall?")
        view = self.change(self.app.create({"condition": "A"}), query="Sport outfit. What is recall?")
        self.assertEqual(view["generation_jobs"], [])
        view = self.change(view, "cancel", question_id=view["question"]["question_id"])
        self.assertEqual(view["generation_jobs"][0]["settings"], DEFAULT_SETTINGS)

    def test_four_branch_reveal_repair_and_history_isolation(self):
        service = TutorComparisons(AppearanceComparisonFixture(), self.temp.name)
        try:
            task_id = service.create({"request_id": "new", "domain": "appearance"})["task_id"]
            def current(): return service.view(service.get(task_id))
            def change(op, c=None, **data):
                v = current(); key = "expected_revision" if c is None else "expected_branch_revision"
                revision = v["revision"] if c is None else v["branches"][c]["branch_revision"]
                return service.mutate(task_id, op, {"request_id": uuid.uuid4().hex, key: revision, **data}, c)
            def settled():
                end = time.monotonic() + 5
                while time.monotonic() < end:
                    v = current()
                    if all(b["status"] not in ("processing", "idle") for b in v["branches"].values()): return v
                    time.sleep(.005)
                self.fail("Comparison did not settle")
            change("start", query="Compare a casual look."); v = settled()
            self.assertFalse(v["results_visible"])
            self.assertEqual(v["baseline"]["settings"], DEFAULT_SETTINGS)
            for c, option in (("A", "c2"), ("S", "c1")):
                change("answer", c, question_id=v["branches"][c]["question"]["question_id"], response={"option_id": option})
                v = settled()
                if c == "A": self.assertFalse(v["results_visible"])
            self.assertTrue(v["results_visible"])
            self.assertEqual(v["branches"]["A"]["result"]["state"]["settings"]["accessory"], "none")
            self.assertEqual(v["branches"]["S"]["result"]["state"]["settings"]["outfit"], "sport")
            first = deepcopy(v["first_reveal"])
            change("request", "E", query="Make it green and slightly larger."); settled()
            change("undo", "E", field="jacket_color"); v = settled()
            self.assertEqual(v["branches"]["E"]["result"]["state"]["settings"]["scale"], 1.05)
            self.assertEqual(v["branches"]["S"]["result"]["state"]["settings"]["scale"], 1.0)
            self.assertEqual(v["first_reveal"], first)
        finally: service.shutdown()


if __name__ == "__main__": unittest.main()
