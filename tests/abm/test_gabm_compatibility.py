"""Contracts retained when adopting the published GABM 0.3 APIs."""

import pytest

from gabm.abm.attribute import GABMAttribute, GABMAttributeID, GABMAttributeMap
from gabm.abm.attributes.gender import GENDER_DESCRIPTIONS, GenderID
from gabm.abm.environment import Nation

from cag.abm.attributes.ethnicity import (
    EthnicityID,
    ETHNICITY_DESCRIPTIONS,
)
from cag.abm.attributes.family import FamilyID, FAMILY_DESCRIPTIONS
from cag.abm.attributes.income import INCOME_DESCRIPTIONS, IncomeID
from cag.abm.attributes.politics import Politics, PoliticsID, SurveyPoliticsMap
from cag.abm.attributes.region import REGION_DESCRIPTIONS, RegionID
from cag.abm.environment import SurveyedNation


@pytest.mark.parametrize("id_type,attribute_type,map_type,size", [
    (PoliticsID, Politics, SurveyPoliticsMap, 9),
])
def test_survey_attribute_contract(id_type, attribute_type, map_type, size):
    mapping = map_type()
    assert isinstance(mapping, GABMAttributeMap)
    assert len(mapping) == size
    for ordinal in range(size):
        identifier = id_type(ordinal)
        assert isinstance(identifier, GABMAttributeID)
        assert identifier.id == ordinal
        assert str(identifier) == f"{id_type.__name__}({ordinal})"
        assert repr(identifier) == str(identifier)
        assert identifier == id_type(ordinal)
        assert identifier != id_type(size)
        assert identifier != GABMAttributeID(ordinal)
        assert hash(identifier) == hash(id_type(ordinal))
        attribute = mapping.get(identifier)
        assert isinstance(attribute, attribute_type)
        assert isinstance(attribute, GABMAttribute)
        assert attribute.id == identifier
        assert str(attribute) == (
            f"{attribute_type.__name__}(id={identifier}, "
            f"description='{attribute.description}')"
        )
        cloned = attribute_type(identifier, attribute.description)
        assert str(cloned) == str(attribute)
    assert mapping.get(id_type(0)).description == "unknown"
    assert mapping.get(id_type(size)) is None


def test_attribute_ids_use_positional_enum_construction():
    assert PoliticsID(4) == PoliticsID.CENTRE
    assert EthnicityID(1) == EthnicityID.WHITE
    assert FamilyID(2) == FamilyID.PARENT
    assert Politics(
        politics_id=PoliticsID.CENTRE, description="centre",
    ).id == PoliticsID.CENTRE


def test_place_remains_an_alias_for_framework_name():
    nation = SurveyedNation(year=2024, place="United Kingdom")
    assert isinstance(nation, Nation)
    assert nation.year == 2024
    assert nation.place == nation.name == "United Kingdom"
    nation.place = "UK"
    assert nation.name == "UK"
    nation.name = "Britain"
    assert nation.place == "Britain"


def test_nation_preserves_supplied_survey_mappings():
    gender_descriptions = dict(GENDER_DESCRIPTIONS)
    region_descriptions = dict(REGION_DESCRIPTIONS)
    ethnicity_descriptions = dict(ETHNICITY_DESCRIPTIONS)
    family_descriptions = dict(FAMILY_DESCRIPTIONS)
    income_descriptions = dict(INCOME_DESCRIPTIONS)
    politics = SurveyPoliticsMap()
    nation = SurveyedNation(
        gender_descriptions=gender_descriptions,
        region_descriptions=region_descriptions,
        ethnicity_descriptions=ethnicity_descriptions,
        family_descriptions=family_descriptions,
        income_descriptions=income_descriptions,
        politics_map=politics,
    )
    assert nation.gender_descriptions is gender_descriptions
    assert nation.region_descriptions is region_descriptions
    assert nation.ethnicity_descriptions is ethnicity_descriptions
    assert nation.family_descriptions is family_descriptions
    assert nation.income_descriptions is income_descriptions
    assert nation.politics_map is politics
    assert nation.ethnicity_descriptions[EthnicityID.ASIAN] == "asian"
    assert nation.region_descriptions[RegionID.LONDON] == "London"
    assert nation.gender_descriptions[GenderID.FEMALE] == "female"
    assert nation.income_descriptions[IncomeID.UNDER_5000] == "under £5,000 per year"


def test_default_ethnicity_descriptions_use_cag_survey_categories():
    nation = SurveyedNation()
    assert nation.ethnicity_descriptions[EthnicityID.WHITE] == "white"
    assert nation.ethnicity_descriptions[EthnicityID.BLACK] == "black"


def test_default_family_descriptions_use_cag_survey_categories():
    nation = SurveyedNation()
    assert nation.family_descriptions[FamilyID.NOT_PARENT] == "not a parent"
    assert nation.family_descriptions[FamilyID.PARENT] == "a parent"


def test_default_income_descriptions_use_cag_survey_categories():
    nation = SurveyedNation()
    assert nation.income_descriptions[IncomeID.UNDER_5000] == "under £5,000 per year"
    assert nation.income_descriptions[IncomeID.OVER_150000] == "£150,000 and over"


def test_default_region_descriptions_use_cag_survey_categories():
    nation = SurveyedNation()
    assert nation.region_descriptions[RegionID.LONDON] == "London"
    assert nation.region_descriptions[RegionID.NON_UK] == "Non UK"


def test_default_gender_descriptions_use_framework_categories():
    nation = SurveyedNation()
    assert nation.gender_descriptions[GenderID.FEMALE] == "female"
    assert nation.gender_descriptions[GenderID.MALE] == "male"
