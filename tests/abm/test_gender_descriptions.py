"""Gender description mapping behavior in SurveyedNation/SurveyedCitizen."""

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


def _nation_with_gender(gender_descriptions):
    return SurveyedNation(
        year=2026,
        place="UK",
        gender_descriptions=gender_descriptions,
        region_descriptions=REGION_DESCRIPTIONS,
        education_descriptions=EDUCATION_DESCRIPTIONS,
        ethnicity_descriptions=ETHNICITY_DESCRIPTIONS,
        family_descriptions=FAMILY_DESCRIPTIONS,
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


def _citizen(environment, gender_id=GenderID.MALE):
    return SurveyedCitizen(
        agent_id=1,
        environment=environment,
        year_of_birth=2000,
        gender_id=gender_id,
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
        rwa_id=HIGH,
    )


def test_default_gender_mapping_renders_expected_persona_text():
    nation = _nation_with_gender(GENDER_DESCRIPTIONS)
    citizen = _citizen(nation)

    assert "gender=male" in str(citizen)
    assert "year old male living in the London." in citizen.get_persona()


def test_custom_gender_mapping_renders_custom_persona_text():
    custom = dict(GENDER_DESCRIPTIONS)
    custom[GenderID.MALE] = "man"
    nation = _nation_with_gender(custom)
    citizen = _citizen(nation)

    assert "gender=man" in str(citizen)
    assert "year old man living in the London." in citizen.get_persona()


def test_missing_gender_mapping_key_fails_with_keyerror():
    incomplete = {GenderID.UNKNOWN: "unknown"}
    nation = _nation_with_gender(incomplete)
    citizen = _citizen(nation)

    with pytest.raises(KeyError):
        citizen.get_persona()
    with pytest.raises(KeyError):
        str(citizen)


def test_explicit_empty_mapping_is_supported_and_fails_only_on_lookup():
    nation = _nation_with_gender({})
    citizen = _citizen(nation)

    with pytest.raises(KeyError):
        citizen.get_persona()
    with pytest.raises(KeyError):
        str(citizen)


def test_custom_dict_mapping_remains_live_after_environment_construction():
    custom = dict(GENDER_DESCRIPTIONS)
    nation = _nation_with_gender(custom)
    citizen = _citizen(nation)
    custom[GenderID.MALE] = "edited after init"

    assert "year old edited after init living in the London." in citizen.get_persona()


def test_reassigning_gender_descriptions_changes_rendering():
    nation = _nation_with_gender(GENDER_DESCRIPTIONS)
    citizen = _citizen(nation)
    custom = dict(GENDER_DESCRIPTIONS)
    custom[GenderID.MALE] = "reassigned gender label"

    nation.gender_descriptions = custom

    assert "year old reassigned gender label living in the London." in citizen.get_persona()
