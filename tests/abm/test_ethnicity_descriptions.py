"""Ethnicity description mapping behavior in SurveyedNation/SurveyedCitizen."""

import pytest

from gabm.abm.attributes.gender import GENDER_DESCRIPTIONS, GenderID

from cag.abm.agent import SurveyedCitizen
from cag.abm.attributes.education import EducationID, EDUCATION_DESCRIPTIONS
from cag.abm.attributes.ethnicity import EthnicityID, ETHNICITY_DESCRIPTIONS
from cag.abm.attributes.family import FamilyID, FAMILY_DESCRIPTIONS
from cag.abm.attributes.income import INCOME_DESCRIPTIONS, IncomeID
from cag.abm.attributes.politics import PoliticsID, SurveyPoliticsMap
from cag.abm.attributes.region import RegionID, REGION_DESCRIPTIONS
from cag.abm.attributes.trait import (
    ConformTradMap,
    EDOMap,
    OpennessMap,
    RWAMap,
    SDOMap,
    SelfEnhMap,
    SelfTranscMap,
    HIGH,
)
from cag.abm.democracy.elections.brexit import BrexitVoteID, BrexitVoteMap
from cag.abm.democracy.elections.ukge2019 import UKGE2019VoteID, UKGE2019VoteMap
from cag.abm.environment import SurveyedNation


def _nation_with_ethnicity(ethnicity_descriptions):
    return SurveyedNation(
        year=2026,
        place="UK",
        gender_descriptions=GENDER_DESCRIPTIONS,
        region_descriptions=REGION_DESCRIPTIONS,
        education_descriptions=EDUCATION_DESCRIPTIONS,
        ethnicity_descriptions=ethnicity_descriptions,
        income_descriptions=INCOME_DESCRIPTIONS,
        politics_map=SurveyPoliticsMap(),
        family_descriptions=FAMILY_DESCRIPTIONS,
        ukge2019_vote_map=UKGE2019VoteMap(0),
        brexit_vote_map=BrexitVoteMap(1),
        selftransc_map=SelfTranscMap,
        selfenh_map=SelfEnhMap,
        openness_map=OpennessMap,
        conformtrad_map=ConformTradMap,
        sdo_map=SDOMap,
        edo_map=EDOMap,
        rwa_map=RWAMap,
    )


def _citizen(environment, ethnicity_id=EthnicityID.WHITE):
    return SurveyedCitizen(
        agent_id=1,
        environment=environment,
        year_of_birth=2000,
        gender_id=GenderID.MALE,
        region_id=RegionID.LONDON,
        ethnicity_id=ethnicity_id,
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
        rwa_id=HIGH,
    )


def test_default_ethnicity_mapping_renders_expected_persona_text():
    nation = _nation_with_ethnicity(ETHNICITY_DESCRIPTIONS)
    citizen = _citizen(nation)

    assert "ethnicity=white" in str(citizen)
    assert "My ethnicity is white." in citizen.get_persona()


def test_custom_ethnicity_mapping_renders_custom_persona_text():
    custom = dict(ETHNICITY_DESCRIPTIONS)
    custom[EthnicityID.WHITE] = "custom ethnicity label"
    nation = _nation_with_ethnicity(custom)
    citizen = _citizen(nation)

    assert "ethnicity=custom ethnicity label" in str(citizen)
    assert "My ethnicity is custom ethnicity label." in citizen.get_persona()


@pytest.mark.parametrize("ethnicity_id", [EthnicityID.UNKNOWN, EthnicityID.OTHER])
def test_custom_labels_for_suppressed_ids_remain_suppressed(ethnicity_id):
    custom = dict(ETHNICITY_DESCRIPTIONS)
    custom[EthnicityID.UNKNOWN] = "prefer not to say"
    custom[EthnicityID.OTHER] = "another background"
    nation = _nation_with_ethnicity(custom)
    citizen = _citizen(nation, ethnicity_id=ethnicity_id)

    persona = citizen.get_persona()
    assert "prefer not to say" not in persona
    assert "another background" not in persona
    assert "My ethnicity is" not in persona


def test_unknown_or_other_labels_on_non_suppressed_ids_are_not_suppressed():
    custom = dict(ETHNICITY_DESCRIPTIONS)
    custom[EthnicityID.WHITE] = "unknown"
    custom[EthnicityID.ASIAN] = "other"

    white_citizen = _citizen(_nation_with_ethnicity(custom), ethnicity_id=EthnicityID.WHITE)
    asian_citizen = _citizen(_nation_with_ethnicity(custom), ethnicity_id=EthnicityID.ASIAN)

    assert "My ethnicity is unknown." in white_citizen.get_persona()
    assert "My ethnicity is other." in asian_citizen.get_persona()


def test_missing_ethnicity_mapping_key_fails_with_keyerror():
    incomplete = {EthnicityID.UNKNOWN: "unknown"}
    nation = _nation_with_ethnicity(incomplete)
    citizen = _citizen(nation)

    with pytest.raises(KeyError):
        citizen.get_persona()
    with pytest.raises(KeyError):
        str(citizen)


def test_explicit_empty_mapping_is_supported_and_fails_only_on_lookup():
    nation = _nation_with_ethnicity({})
    citizen = _citizen(nation)

    with pytest.raises(KeyError):
        citizen.get_persona()
    with pytest.raises(KeyError):
        str(citizen)


def test_custom_dict_mapping_remains_live_after_environment_construction():
    custom = dict(ETHNICITY_DESCRIPTIONS)
    nation = _nation_with_ethnicity(custom)
    citizen = _citizen(nation)
    custom[EthnicityID.WHITE] = "edited after init"

    assert "My ethnicity is edited after init." in citizen.get_persona()


def test_reassigning_ethnicity_descriptions_changes_rendering():
    nation = _nation_with_ethnicity(ETHNICITY_DESCRIPTIONS)
    citizen = _citizen(nation)
    custom = dict(ETHNICITY_DESCRIPTIONS)
    custom[EthnicityID.WHITE] = "reassigned ethnicity label"

    nation.ethnicity_descriptions = custom

    assert "My ethnicity is reassigned ethnicity label." in citizen.get_persona()
