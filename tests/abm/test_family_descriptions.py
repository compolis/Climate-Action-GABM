"""Family description mapping behavior in SurveyedNation/SurveyedCitizen."""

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


def _nation_with_family(family_descriptions):
    return SurveyedNation(
        year=2026,
        place="UK",
        gender_descriptions=GENDER_DESCRIPTIONS,
        region_descriptions=REGION_DESCRIPTIONS,
        education_descriptions=EDUCATION_DESCRIPTIONS,
        ethnicity_descriptions=ETHNICITY_DESCRIPTIONS,
        family_descriptions=family_descriptions,
        income_descriptions=INCOME_DESCRIPTIONS,
        politics_map=SurveyPoliticsMap(),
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


def _citizen(environment, family_id=FamilyID.NOT_PARENT):
    return SurveyedCitizen(
        agent_id=1,
        environment=environment,
        year_of_birth=2000,
        gender_id=GenderID.MALE,
        region_id=RegionID.LONDON,
        ethnicity_id=EthnicityID.WHITE,
        income_id=IncomeID.BETWEEN_40000_AND_44999,
        education_id=EducationID.NO_FORMAL_QUALIFICATIONS,
        politics_id=PoliticsID.CENTRE,
        family_id=family_id,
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


def test_default_family_mapping_renders_expected_persona_text():
    nation = _nation_with_family(FAMILY_DESCRIPTIONS)
    citizen = _citizen(nation)

    assert "family=not a parent" in str(citizen)
    assert "I am not a parent." in citizen.get_persona()


def test_custom_family_mapping_renders_custom_persona_text():
    custom = dict(FAMILY_DESCRIPTIONS)
    custom[FamilyID.NOT_PARENT] = "without children"
    nation = _nation_with_family(custom)
    citizen = _citizen(nation)

    assert "family=without children" in str(citizen)
    assert "I am without children." in citizen.get_persona()


def test_custom_unknown_label_is_suppressed_by_unknown_id():
    custom = dict(FAMILY_DESCRIPTIONS)
    custom[FamilyID.UNKNOWN] = "prefer not to say"
    nation = _nation_with_family(custom)
    citizen = _citizen(nation, family_id=FamilyID.UNKNOWN)

    persona = citizen.get_persona()
    assert "I am prefer not to say." not in persona


def test_non_unknown_id_with_unknown_text_is_not_suppressed():
    custom = dict(FAMILY_DESCRIPTIONS)
    custom[FamilyID.PARENT] = "unknown"
    nation = _nation_with_family(custom)
    citizen = _citizen(nation, family_id=FamilyID.PARENT)

    persona = citizen.get_persona()
    assert "I am unknown." in persona


def test_missing_family_mapping_key_fails_with_keyerror():
    incomplete = {FamilyID.UNKNOWN: "unknown"}
    nation = _nation_with_family(incomplete)
    citizen = _citizen(nation)

    with pytest.raises(KeyError):
        citizen.get_persona()
    with pytest.raises(KeyError):
        str(citizen)


def test_explicit_empty_mapping_is_supported_and_fails_only_on_lookup():
    nation = _nation_with_family({})
    citizen = _citizen(nation)

    with pytest.raises(KeyError):
        citizen.get_persona()
    with pytest.raises(KeyError):
        str(citizen)


def test_custom_dict_mapping_remains_live_after_environment_construction():
    custom = dict(FAMILY_DESCRIPTIONS)
    nation = _nation_with_family(custom)
    citizen = _citizen(nation)
    custom[FamilyID.NOT_PARENT] = "edited after init"

    assert "I am edited after init." in citizen.get_persona()


def test_reassigning_family_descriptions_changes_rendering():
    nation = _nation_with_family(FAMILY_DESCRIPTIONS)
    citizen = _citizen(nation)
    custom = dict(FAMILY_DESCRIPTIONS)
    custom[FamilyID.NOT_PARENT] = "reassigned family label"

    nation.family_descriptions = custom

    assert "I am reassigned family label." in citizen.get_persona()
