"""Region description mapping behavior in SurveyedNation/SurveyedCitizen."""

import pytest

from gabm.abm.attributes.gender import GENDER_DESCRIPTIONS, GenderID

from cag.abm.agent import SurveyedCitizen
from cag.abm.attributes.education import EducationID, EDUCATION_DESCRIPTIONS
from cag.abm.attributes.ethnicity import EthnicityID, ETHNICITY_DESCRIPTIONS
from cag.abm.attributes.family import FamilyID, FAMILY_DESCRIPTIONS
from cag.abm.attributes.income import INCOME_DESCRIPTIONS, IncomeID
from cag.abm.attributes.politics import PoliticsID, SurveyPoliticsMap
from cag.abm.attributes.region import REGION_DESCRIPTIONS, RegionID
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


def _nation_with_region(region_descriptions):
    return SurveyedNation(
        year=2026,
        place="UK",
        gender_descriptions=GENDER_DESCRIPTIONS,
        region_descriptions=region_descriptions,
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


def _citizen(environment, region_id=RegionID.LONDON):
    return SurveyedCitizen(
        agent_id=1,
        environment=environment,
        year_of_birth=2000,
        gender_id=GenderID.MALE,
        region_id=region_id,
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


def test_default_region_mapping_renders_expected_persona_text():
    nation = _nation_with_region(REGION_DESCRIPTIONS)
    citizen = _citizen(nation)

    assert "region=London" in str(citizen)
    assert "living in the London." in citizen.get_persona()


def test_custom_region_mapping_renders_custom_persona_text():
    custom = dict(REGION_DESCRIPTIONS)
    custom[RegionID.LONDON] = "capital city"
    nation = _nation_with_region(custom)
    citizen = _citizen(nation)

    assert "region=capital city" in str(citizen)
    assert "living in the capital city." in citizen.get_persona()


def test_missing_region_mapping_key_fails_with_keyerror():
    incomplete = {RegionID.UNKNOWN: "unknown"}
    nation = _nation_with_region(incomplete)
    citizen = _citizen(nation)

    with pytest.raises(KeyError):
        citizen.get_persona()
    with pytest.raises(KeyError):
        str(citizen)


def test_explicit_empty_mapping_is_supported_and_fails_only_on_lookup():
    nation = _nation_with_region({})
    citizen = _citizen(nation)

    with pytest.raises(KeyError):
        citizen.get_persona()
    with pytest.raises(KeyError):
        str(citizen)


def test_custom_dict_mapping_remains_live_after_environment_construction():
    custom = dict(REGION_DESCRIPTIONS)
    nation = _nation_with_region(custom)
    citizen = _citizen(nation)
    custom[RegionID.LONDON] = "edited after init"

    assert "living in the edited after init." in citizen.get_persona()


def test_reassigning_region_descriptions_changes_rendering():
    nation = _nation_with_region(REGION_DESCRIPTIONS)
    citizen = _citizen(nation)
    custom = dict(REGION_DESCRIPTIONS)
    custom[RegionID.LONDON] = "reassigned region label"

    nation.region_descriptions = custom

    assert "living in the reassigned region label." in citizen.get_persona()


def test_unmapped_region_id_now_raises_keyerror():
    nation = _nation_with_region(REGION_DESCRIPTIONS)
    citizen = _citizen(nation, region_id=RegionID(14))

    with pytest.raises(KeyError):
        citizen.get_persona()
    with pytest.raises(KeyError):
        str(citizen)
