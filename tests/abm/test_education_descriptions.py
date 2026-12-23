"""Education description mapping behavior in SurveyedNation/SurveyedCitizen."""

import pytest

from gabm.abm.attributes.gender import GENDER_DESCRIPTIONS, GenderID

from cag.abm.agent import SurveyedCitizen
from cag.abm.attributes.education import (
    EducationID,
    EDUCATION_DESCRIPTIONS,
)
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


def _nation_with_education(education_descriptions):
    return SurveyedNation(
        year=2026,
        place="UK",
        gender_descriptions=GENDER_DESCRIPTIONS,
        region_descriptions=REGION_DESCRIPTIONS,
        education_descriptions=education_descriptions,
        ethnicity_descriptions=ETHNICITY_DESCRIPTIONS,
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


def _citizen(environment, education_id=EducationID.NO_FORMAL_QUALIFICATIONS):
    return SurveyedCitizen(
        agent_id=1,
        environment=environment,
        year_of_birth=2000,
        gender_id=GenderID.MALE,
        region_id=RegionID.LONDON,
        ethnicity_id=EthnicityID.WHITE,
        income_id=IncomeID.BETWEEN_40000_AND_44999,
        education_id=education_id,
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


def test_default_education_mapping_renders_expected_persona_text():
    nation = _nation_with_education(EDUCATION_DESCRIPTIONS)
    citizen = _citizen(nation)

    assert "no formal qualifications" in citizen.get_persona()
    assert "education=no formal qualifications" in str(citizen)


def test_custom_education_mapping_renders_custom_persona_text():
    custom = dict(EDUCATION_DESCRIPTIONS)
    custom[EducationID.NO_FORMAL_QUALIFICATIONS] = "custom education label"
    nation = _nation_with_education(custom)
    citizen = _citizen(nation)

    assert "custom education label" in citizen.get_persona()
    assert "education=custom education label" in str(citizen)


def test_custom_unknown_label_is_suppressed_by_unknown_id():
    custom = dict(EDUCATION_DESCRIPTIONS)
    custom[EducationID.UNKNOWN] = "prefer not to say"
    nation = _nation_with_education(custom)
    citizen = _citizen(nation, education_id=EducationID.UNKNOWN)

    persona = citizen.get_persona()
    assert "prefer not to say" not in persona


def test_non_unknown_id_with_unknown_text_is_not_suppressed():
    custom = dict(EDUCATION_DESCRIPTIONS)
    custom[EducationID.NO_FORMAL_QUALIFICATIONS] = "unknown"
    nation = _nation_with_education(custom)
    citizen = _citizen(nation, education_id=EducationID.NO_FORMAL_QUALIFICATIONS)

    persona = citizen.get_persona()
    assert "I have a unknown." in persona


def test_missing_education_mapping_key_fails_with_keyerror():
    incomplete = {EducationID.UNKNOWN: "unknown"}
    nation = _nation_with_education(incomplete)
    citizen = _citizen(nation)

    with pytest.raises(KeyError):
        citizen.get_persona()
    with pytest.raises(KeyError):
        str(citizen)


def test_custom_dict_mapping_remains_live_after_environment_construction():
    custom = dict(EDUCATION_DESCRIPTIONS)
    nation = _nation_with_education(custom)
    citizen = _citizen(nation)
    custom[EducationID.NO_FORMAL_QUALIFICATIONS] = "edited after init"

    assert "edited after init" in citizen.get_persona()


def test_removing_unknown_from_live_custom_mapping_fails_when_unknown_is_rendered():
    custom = dict(EDUCATION_DESCRIPTIONS)
    nation = _nation_with_education(custom)
    citizen = _citizen(nation, education_id=EducationID.UNKNOWN)
    custom.pop(EducationID.UNKNOWN)

    with pytest.raises(KeyError):
        citizen.get_persona()

def test_reassigning_education_descriptions_changes_rendering():
    nation = _nation_with_education(EDUCATION_DESCRIPTIONS)
    citizen = _citizen(nation)
    custom = dict(EDUCATION_DESCRIPTIONS)
    custom[EducationID.NO_FORMAL_QUALIFICATIONS] = "reassigned descriptions label"

    nation.education_descriptions = custom

    assert "reassigned descriptions label" in citizen.get_persona()
