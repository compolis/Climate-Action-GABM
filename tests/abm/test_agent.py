
import unittest
from unittest import mock
from cag.abm.agent import SurveyedCitizen
from cag.abm.environment import SurveyedNation
from cag.abm.attributes.region import REGION_DESCRIPTIONS
from cag.abm.attributes.education import EDUCATION_DESCRIPTIONS
from cag.abm.attributes.ethnicity import ETHNICITY_DESCRIPTIONS
from cag.abm.attributes.income import INCOME_DESCRIPTIONS
from cag.abm.attributes.politics import SurveyPoliticsMap
from cag.abm.attributes.family import FAMILY_DESCRIPTIONS
from cag.abm.democracy.elections.ukge2019 import UKGE2019VoteID, UKGE2019VoteMap
from cag.abm.democracy.elections.brexit import BrexitVoteID, BrexitVoteMap
from gabm.abm.attributes.gender import GENDER_DESCRIPTIONS, GenderID
from cag.abm.attributes.ethnicity import EthnicityID
from cag.abm.attributes.income import IncomeID
from cag.abm.attributes.politics import PoliticsID
from cag.abm.attributes.education import EducationID
from cag.abm.attributes.region import RegionID
from cag.abm.attributes.family import FamilyID
from cag.abm.attributes.trait import (
    SelfTranscMap,
    SelfEnhMap,
    OpennessMap,
    ConformTradMap,
    SDOMap,
    EDOMap,
    RWAMap,
    HIGH,
    LOW,
    MODERATE,
    TraitLevel,
    TraitLevelMap,
    UNKNOWN,
)

class TestSurveyedCitizen(unittest.TestCase):
    def setUp(self):
        self.gender_descriptions = GENDER_DESCRIPTIONS
        self.region_descriptions = REGION_DESCRIPTIONS
        self.education_descriptions = EDUCATION_DESCRIPTIONS
        self.ethnicity_descriptions = ETHNICITY_DESCRIPTIONS
        self.income_descriptions = INCOME_DESCRIPTIONS
        self.politics_map = SurveyPoliticsMap()
        self.family_descriptions = FAMILY_DESCRIPTIONS
        self.ukge2019_vote_map = UKGE2019VoteMap(0)
        self.brexit_vote_map = BrexitVoteMap(1)
        self.selftransc_map = SelfTranscMap
        self.selfenh_map = SelfEnhMap
        self.openness_map = OpennessMap
        self.conformtrad_map = ConformTradMap
        self.sdo_map = SDOMap
        self.edo_map = EDOMap
        self.rwa_map = RWAMap
        self.env = SurveyedNation(
            year=2026,
            place="UK",
            gender_descriptions=self.gender_descriptions,
            region_descriptions=self.region_descriptions,
            education_descriptions=self.education_descriptions,
            ethnicity_descriptions=self.ethnicity_descriptions,
            income_descriptions=self.income_descriptions,
            politics_map=self.politics_map,
            family_descriptions=self.family_descriptions,
            ukge2019_vote_map=self.ukge2019_vote_map,
            brexit_vote_map=self.brexit_vote_map,
            selftransc_map=self.selftransc_map,
            selfenh_map=self.selfenh_map,
            openness_map=self.openness_map,
            conformtrad_map=self.conformtrad_map,
            sdo_map=self.sdo_map,
            edo_map=self.edo_map,
            rwa_map=self.rwa_map
        )

    def _make_trait_map(self, unknown: str, low: str, moderate: str, high: str):
        return TraitLevelMap({
            UNKNOWN: TraitLevel(UNKNOWN, unknown),
            LOW: TraitLevel(LOW, low),
            MODERATE: TraitLevel(MODERATE, moderate),
            HIGH: TraitLevel(HIGH, high),
        })

    def test_agent_str_and_persona(self):
        agent = SurveyedCitizen(
            agent_id=1,
            environment=self.env,
            year_of_birth=2000,
            gender_id=GenderID.MALE,
            region_id=RegionID.LONDON,
            ethnicity_id=EthnicityID.WHITE,
            income_id=IncomeID.BETWEEN_40000_AND_44999,
            education_id=EducationID.NO_FORMAL_QUALIFICATIONS,
            politics_id=PoliticsID.CENTRE,
            family_id=FamilyID.NOT_PARENT,
            ukge2019_vote_id=UKGE2019VoteID.CONSERVATIVE,
            brexit_vote_id=BrexitVoteID.LEAVE,
            selftransc_id=HIGH,
            selfenh_id=HIGH,
            openness_id=HIGH,
            conformtrad_id=HIGH,
            sdo_id=HIGH,
            edo_id=HIGH,
            rwa_id=HIGH
        )
        s = str(agent)
        self.assertIn("London", s)
        self.assertIn("Conservative", s)
        self.assertIn("voted to leave", s)
        persona = agent.get_persona()
        self.assertIn("London", persona)
        self.assertIn("Conservative", persona)
        self.assertIn("voted to leave", persona)

    def test_unknown_vote(self):
        agent = SurveyedCitizen(
            agent_id=2,
            environment=self.env,
            year_of_birth=2000,
            gender_id=GenderID.FEMALE,
            region_id=RegionID.LONDON,
            ethnicity_id=EthnicityID.WHITE,
            income_id=IncomeID.BETWEEN_40000_AND_44999,
            education_id=EducationID.NO_FORMAL_QUALIFICATIONS,
            politics_id=PoliticsID.CENTRE,
            family_id=FamilyID.NOT_PARENT,
            ukge2019_vote_id=None,
            brexit_vote_id=None,
            selftransc_id=HIGH,
            selfenh_id=HIGH,
            openness_id=HIGH,
            conformtrad_id=HIGH,
            sdo_id=HIGH,
            edo_id=HIGH,
            rwa_id=HIGH
        )
        # Should not raise, should include 'Unknown' for votes
        try:
            s = str(agent)
            persona = agent.get_persona()
        except TypeError:
            self.fail("SurveyedCitizen.__str__ or get_persona() raised TypeError on None vote IDs")
        self.assertIn("Unknown", s)
        self.assertIn("Unknown", persona)

    def test_get_survey_profile_exports_snapshot_of_stored_levels(self):
        agent = SurveyedCitizen(
            agent_id=3,
            environment=self.env,
            year_of_birth=2000,
            gender_id=GenderID.FEMALE,
            region_id=RegionID.LONDON,
            ethnicity_id=EthnicityID.WHITE,
            income_id=IncomeID.BETWEEN_40000_AND_44999,
            education_id=EducationID.NO_FORMAL_QUALIFICATIONS,
            politics_id=PoliticsID.CENTRE,
            family_id=FamilyID.NOT_PARENT,
            ukge2019_vote_id=UKGE2019VoteID.CONSERVATIVE,
            brexit_vote_id=BrexitVoteID.LEAVE,
            selftransc_id=LOW,
            selfenh_id=HIGH,
            openness_id=MODERATE,
            conformtrad_id=LOW,
            sdo_id=HIGH,
            edo_id=MODERATE,
            rwa_id=LOW,
        )
        profile = agent.get_survey_profile()
        assert set(profile.keys()) == {
            "selftransc",
            "selfenh",
            "openness",
            "conformtrad",
            "sdo",
            "edo",
            "rwa",
        }
        assert profile["selftransc"] == LOW
        assert profile["selfenh"] == HIGH
        assert profile["openness"] == MODERATE
        assert profile["conformtrad"] == LOW
        assert profile["sdo"] == HIGH
        assert profile["edo"] == MODERATE
        assert profile["rwa"] == LOW

    def test_get_survey_profile_preserves_arbitrary_and_none_levels(self):
        agent = SurveyedCitizen(
            agent_id=33,
            environment=self.env,
            selftransc_id=999,
            selfenh_id=None,
            openness_id=LOW,
            conformtrad_id=MODERATE,
            sdo_id=HIGH,
            edo_id=UNKNOWN,
            rwa_id=2,
        )
        profile = agent.get_survey_profile()
        assert profile["selftransc"] == 999
        assert profile["selfenh"] is None
        assert profile["rwa"] == 2

    def test_get_survey_profile_returns_enum_members_unchanged(self):
        agent = SurveyedCitizen(
            agent_id=34,
            environment=self.env,
            selftransc_id=LOW,
            selfenh_id=HIGH,
            openness_id=MODERATE,
            conformtrad_id=LOW,
            sdo_id=HIGH,
            edo_id=MODERATE,
            rwa_id=LOW,
        )
        profile = agent.get_survey_profile()
        assert profile["selftransc"] is LOW
        assert profile["selfenh"] is HIGH
        assert profile["openness"] is MODERATE

    def test_get_survey_profile_is_snapshot_not_live_view(self):
        agent = SurveyedCitizen(
            agent_id=35,
            environment=self.env,
            selftransc_id=LOW,
            selfenh_id=HIGH,
            openness_id=MODERATE,
            conformtrad_id=LOW,
            sdo_id=HIGH,
            edo_id=MODERATE,
            rwa_id=LOW,
        )
        first = agent.get_survey_profile()
        first["selftransc"] = 999
        first["selfenh"] = None

        assert agent.selftransc_id is LOW
        assert agent.selfenh_id is HIGH

        second = agent.get_survey_profile()
        assert second["selftransc"] is LOW
        assert second["selfenh"] is HIGH

    def test_custom_trait_descriptions_appear_in_persona_with_exact_values_order(self):
        self.env.selftransc_map = self._make_trait_map(
            unknown="unknown",
            low="selftransc-low custom",
            moderate="selftransc-moderate custom",
            high="selftransc-high custom",
        )
        self.env.selfenh_map = self._make_trait_map(
            unknown="unknown",
            low="selfenh-low custom",
            moderate="selfenh-moderate custom",
            high="selfenh-high custom",
        )
        self.env.openness_map = self._make_trait_map(
            unknown="unknown",
            low="openness-low custom",
            moderate="openness-moderate custom",
            high="openness-high custom",
        )
        self.env.conformtrad_map = self._make_trait_map(
            unknown="unknown",
            low="conformtrad-low custom",
            moderate="conformtrad-moderate custom",
            high="conformtrad-high custom",
        )
        self.env.sdo_map = self._make_trait_map(
            unknown="unknown",
            low="sdo-low custom",
            moderate="sdo-moderate custom",
            high="sdo-high custom",
        )
        self.env.edo_map = self._make_trait_map(
            unknown="unknown",
            low="edo-low custom",
            moderate="edo-moderate custom",
            high="edo-high custom",
        )
        self.env.rwa_map = self._make_trait_map(
            unknown="unknown",
            low="rwa-low custom",
            moderate="rwa-moderate custom",
            high="rwa-high custom",
        )

        agent = SurveyedCitizen(
            agent_id=4,
            environment=self.env,
            year_of_birth=2000,
            gender_id=GenderID.FEMALE,
            region_id=RegionID.LONDON,
            ethnicity_id=EthnicityID.WHITE,
            income_id=IncomeID.BETWEEN_40000_AND_44999,
            education_id=EducationID.NO_FORMAL_QUALIFICATIONS,
            politics_id=PoliticsID.CENTRE,
            family_id=FamilyID.NOT_PARENT,
            ukge2019_vote_id=UKGE2019VoteID.CONSERVATIVE,
            brexit_vote_id=BrexitVoteID.LEAVE,
            selftransc_id=LOW,
            selfenh_id=HIGH,
            openness_id=MODERATE,
            conformtrad_id=LOW,
            sdo_id=HIGH,
            edo_id=MODERATE,
            rwa_id=LOW,
        )

        persona = agent.get_persona()
        expected_values_section = (
            "When it comes to my core values and worldview: "
            "selftransc-low custom "
            "selfenh-high custom "
            "openness-moderate custom "
            "conformtrad-low custom "
            "sdo-high custom "
            "edo-moderate custom "
            "rwa-low custom"
        )
        self.assertIn("selftransc-low custom", persona)
        self.assertIn("selfenh-high custom", persona)
        self.assertIn("openness-moderate custom", persona)
        self.assertIn("conformtrad-low custom", persona)
        self.assertIn("sdo-high custom", persona)
        self.assertIn("edo-moderate custom", persona)
        self.assertIn("rwa-low custom", persona)
        self.assertEqual(persona.split("\n")[-1], expected_values_section)


class TestDebiasedSurvey(unittest.TestCase):
    """Tests for the two-step Condition B survey in administer_survey()."""

    def _make_citizen(self):
        env = mock.MagicMock()
        citizen = SurveyedCitizen(
            agent_id=42, environment=env, year_of_birth=1985,
            original_survey_data={"page5posttreatment6_5": 4.0},
        )
        citizen.get_persona = mock.MagicMock(return_value="I am a 41 year old engineer.")
        citizen.get_narrative = mock.MagicMock(return_value="I value independence.")
        return citizen

    def test_exact_survey_requests_options_and_recording_order(self):
        from cag.abm import agent as agent_module
        from cag.abm.attributes.opinion_policy import ClimatePolicyID, PACKAGE_SCOPE

        citizen = self._make_citizen()
        citizen._capture_prompts = True
        citizen.environment._next_sim_step.side_effect = [101, 102, 103]
        citizen.get_system_prompt = mock.Mock(return_value="Exact package context\n")
        policy = ClimatePolicyID.BAN_PETROL_CARS
        options = dict(
            api_key="test-key", model="test-model", provider="local",
            temperature=0.25, thinking=True,
        )
        observed = []

        def send(system, user, **kwargs):
            self.assertEqual(kwargs, options)
            self.assertEqual(citizen.survey_assembled_context[policy], [
                (3, "Exact package context\n"),
            ])
            self.assertEqual(citizen._survey_assembled_context_steps[policy], [101])
            if not observed:
                self.assertNotIn(policy, citizen.survey_reasoning)
                self.assertEqual(citizen.prompt_log, [])
                response = "Reasoning verbatim.\n"
            else:
                self.assertEqual(citizen.survey_reasoning[policy], [
                    (3, "Reasoning verbatim.\n"),
                ])
                self.assertEqual(citizen._survey_reasoning_steps[policy], [102])
                self.assertEqual(
                    [entry["stage"] for entry in citizen.prompt_log],
                    ["survey_reasoning"],
                )
                self.assertNotIn(policy, citizen.survey_raw_response)
                self.assertNotIn(policy, citizen.opinion_history)
                response = "F"
            observed.append((system, user))
            return response

        with mock.patch("cag.abm.agent.send_chat", side_effect=send):
            result = citizen.administer_survey(
                policy, day=3, context_policy_id=PACKAGE_SCOPE, **options,
            )

        citizen.get_system_prompt.assert_called_once_with(
            day=3, policy_id=PACKAGE_SCOPE, target_policy_id=policy,
        )
        question = agent_module.SURVEY_QUESTIONS[policy]
        self.assertEqual(observed, [
            ("Exact package context\n", agent_module._DEBIAS_STEP1_TEMPLATE.format(
                anti_sycophancy=agent_module._ANTI_SYCOPHANCY,
                policy_question=question,
            )),
            ("Exact package context\n\n\nYour reasoning about this policy:\n"
             "Reasoning verbatim.\n", agent_module._DEBIAS_STEP2_TEMPLATE.format(
                 policy_question=question,
                 response_options="\n".join(
                     f"{letter}. {label}"
                     for letter, label in agent_module.RESPONSE_LABELS.items()
                 ),
             )),
        ])
        self.assertEqual(result, ("F", 2))
        self.assertEqual(citizen.survey_raw_response[policy], [(3, "F")])
        self.assertEqual(citizen._survey_raw_response_steps[policy], [103])
        self.assertEqual(citizen.opinion_history[policy], [(3, 2)])
        self.assertEqual(
            [entry["stage"] for entry in citizen.prompt_log],
            ["survey_reasoning", "survey_answer"],
        )
        for entry in citizen.prompt_log:
            self.assertEqual(
                (entry["day"], entry["phase"], entry["policy_id"]),
                (3, "survey", str(policy)),
            )

    def test_transport_failure_preserves_only_completed_survey_state(self):
        from cag.abm.attributes.opinion_policy import ClimatePolicyID

        policy = ClimatePolicyID.BAN_PETROL_CARS
        for failure_call in (1, 2):
            with self.subTest(failure_call=failure_call):
                citizen = self._make_citizen()
                citizen._capture_prompts = True
                citizen.environment._next_sim_step.side_effect = [101, 102, 103]
                citizen.get_system_prompt = mock.Mock(return_value="context")
                error = RuntimeError("transport failed")
                responses = [error] if failure_call == 1 else ["notes", error]
                with mock.patch(
                    "cag.abm.agent.send_chat", side_effect=responses,
                ) as send:
                    with self.assertRaises(RuntimeError) as raised:
                        citizen.administer_survey(policy, day=2)
                self.assertIs(raised.exception, error)
                self.assertEqual(send.call_count, failure_call)
                self.assertEqual(citizen.survey_assembled_context[policy], [(2, "context")])
                self.assertNotIn(policy, citizen.survey_raw_response)
                self.assertNotIn(policy, citizen.opinion_history)
                if failure_call == 2:
                    self.assertEqual(citizen.survey_reasoning[policy], [(2, "notes")])
                    self.assertEqual(citizen._survey_reasoning_steps[policy], [102])
                else:
                    self.assertNotIn(policy, citizen.survey_reasoning)
                self.assertEqual(len(citizen.prompt_log), failure_call - 1)

    @mock.patch("cag.abm.agent.send_chat", side_effect=["Some reasoning about factors.", "D"])
    def test_debias_true_two_calls(self, mock_send):
        citizen = self._make_citizen()
        from cag.abm.attributes.opinion_policy import ClimatePolicyID
        citizen.administer_survey(ClimatePolicyID.BAN_PETROL_CARS, day=0)
        self.assertEqual(mock_send.call_count, 2)

    @mock.patch("cag.abm.agent.send_chat", side_effect=["Reasoning text.", "E"])
    def test_debias_step1_has_anti_sycophancy(self, mock_send):
        citizen = self._make_citizen()
        from cag.abm.attributes.opinion_policy import ClimatePolicyID
        citizen.administer_survey(ClimatePolicyID.BAN_PETROL_CARS, day=0)
        step1_user_prompt = mock_send.call_args_list[0][1].get("user_prompt",
                            mock_send.call_args_list[0][0][1] if len(mock_send.call_args_list[0][0]) > 1 else "")
        self.assertIn("faithfully simulate", step1_user_prompt)
        self.assertIn("socially desirable", step1_user_prompt)

    @mock.patch("cag.abm.agent.send_chat", side_effect=["Agent reasoning about policy.", "F"])
    def test_debias_step2_has_reasoning(self, mock_send):
        citizen = self._make_citizen()
        from cag.abm.attributes.opinion_policy import ClimatePolicyID
        citizen.administer_survey(ClimatePolicyID.BAN_PETROL_CARS, day=0)
        step2_system_prompt = mock_send.call_args_list[1][0][0]
        self.assertIn("Agent reasoning about policy.", step2_system_prompt)
        self.assertIn("Your reasoning about this policy:", step2_system_prompt)

    @mock.patch("cag.abm.agent.send_chat", side_effect=["Reasoning.", "C"])
    def test_debias_returns_same_type(self, mock_send):
        citizen = self._make_citizen()
        from cag.abm.attributes.opinion_policy import ClimatePolicyID
        result = citizen.administer_survey(ClimatePolicyID.BAN_PETROL_CARS, day=0)
        self.assertIsInstance(result, tuple)
        self.assertEqual(len(result), 2)
        self.assertIsInstance(result[0], str)
        self.assertIsInstance(result[1], int)
        self.assertEqual(result[0], "C")
        self.assertEqual(result[1], -1)

    @mock.patch("cag.abm.agent.send_chat", side_effect=["Reasoning.", "B"])
    def test_debias_appends_history(self, mock_send):
        citizen = self._make_citizen()
        from cag.abm.attributes.opinion_policy import ClimatePolicyID
        policy = ClimatePolicyID.BAN_PETROL_CARS
        citizen.administer_survey(policy, day=0)
        self.assertIn(policy, citizen.opinion_history)
        self.assertEqual(citizen.opinion_history[policy], [(0, -2)])

    @mock.patch("cag.abm.agent.send_chat", side_effect=["My reasoning text.", "G"])
    def test_debias_stores_reasoning(self, mock_send):
        citizen = self._make_citizen()
        from cag.abm.attributes.opinion_policy import ClimatePolicyID
        policy = ClimatePolicyID.BAN_PETROL_CARS
        citizen.administer_survey(policy, day=0)
        self.assertIn(policy, citizen.survey_reasoning)
        self.assertEqual(len(citizen.survey_reasoning[policy]), 1)
        self.assertEqual(citizen.survey_reasoning[policy][0], (0, "My reasoning text."))

    @mock.patch("cag.abm.agent.send_chat", side_effect=["Some reasoning.", "G. Strongly support"])
    def test_debias_stores_raw_response(self, mock_send):
        citizen = self._make_citizen()
        from cag.abm.attributes.opinion_policy import ClimatePolicyID
        policy = ClimatePolicyID.BAN_PETROL_CARS
        citizen.administer_survey(policy, day=2)
        self.assertIn(policy, citizen.survey_raw_response)
        self.assertEqual(citizen.survey_raw_response[policy], [(2, "G. Strongly support")])


class TestDay0Seeding(unittest.TestCase):
    """Tests for seed_opinion_from_ground_truth and seed_opinion_with_rationale."""

    def _make_citizen(self, raw_value=6.0):
        env = mock.MagicMock()
        citizen = SurveyedCitizen(
            agent_id=42, environment=env, year_of_birth=1985,
            original_survey_data={"page5posttreatment6_5": raw_value},
        )
        citizen.get_persona = mock.MagicMock(return_value="I am a 41 year old engineer.")
        citizen.get_narrative = mock.MagicMock(return_value="I value independence.")
        return citizen

    @mock.patch("cag.abm.agent.send_chat")
    def test_seed_from_ground_truth_no_llm_call(self, mock_send):
        from cag.abm.attributes.opinion_policy import ClimatePolicyID
        citizen = self._make_citizen(raw_value=6.0)
        gt = citizen.seed_opinion_from_ground_truth(ClimatePolicyID.BAN_PETROL_CARS, day=0)
        self.assertEqual(mock_send.call_count, 0)
        self.assertEqual(gt, 2)

    def test_seed_from_ground_truth_writes_history(self):
        from cag.abm.attributes.opinion_policy import ClimatePolicyID
        policy = ClimatePolicyID.BAN_PETROL_CARS
        citizen = self._make_citizen(raw_value=2.0)
        citizen.seed_opinion_from_ground_truth(policy, day=0)
        self.assertEqual(citizen.opinion_history[policy], [(0, -2)])

    def test_seed_from_ground_truth_appends_no_overwrite(self):
        from cag.abm.attributes.opinion_policy import ClimatePolicyID
        policy = ClimatePolicyID.BAN_PETROL_CARS
        citizen = self._make_citizen(raw_value=5.0)
        citizen.opinion_history[policy] = [(-1, 0)]  # pretend prior entry
        citizen.seed_opinion_from_ground_truth(policy, day=0)
        self.assertEqual(citizen.opinion_history[policy], [(-1, 0), (0, 1)])

    @mock.patch("cag.abm.agent.send_chat", return_value="My reasoning.")
    def test_seed_with_rationale_one_llm_call(self, mock_send):
        from cag.abm.attributes.opinion_policy import ClimatePolicyID
        citizen = self._make_citizen(raw_value=6.0)
        gt, rationale = citizen.seed_opinion_with_rationale(
            ClimatePolicyID.BAN_PETROL_CARS, day=0,
        )
        self.assertEqual(mock_send.call_count, 1)
        self.assertEqual(gt, 2)
        self.assertEqual(rationale, "My reasoning.")

    @mock.patch("cag.abm.agent.send_chat", return_value="My reasoning.")
    def test_seed_with_rationale_writes_history_and_reasoning(self, mock_send):
        from cag.abm.attributes.opinion_policy import ClimatePolicyID
        policy = ClimatePolicyID.BAN_PETROL_CARS
        citizen = self._make_citizen(raw_value=7.0)
        citizen.seed_opinion_with_rationale(policy, day=0)
        self.assertEqual(citizen.opinion_history[policy], [(0, 3)])
        self.assertEqual(citizen.survey_reasoning[policy], [(0, "My reasoning.")])

    @mock.patch("cag.abm.agent.send_chat", return_value="Reasoning text.")
    def test_seed_with_rationale_prompt_mentions_response_label(self, mock_send):
        from cag.abm.attributes.opinion_policy import ClimatePolicyID
        policy = ClimatePolicyID.BAN_PETROL_CARS
        citizen = self._make_citizen(raw_value=6.0)  # numeric +2 → "Somewhat support"
        citizen.seed_opinion_with_rationale(policy, day=0)
        user_prompt = mock_send.call_args_list[0][0][1]
        self.assertIn("Somewhat support", user_prompt)
        self.assertIn("your background", user_prompt)


if __name__ == "__main__":
    unittest.main()
