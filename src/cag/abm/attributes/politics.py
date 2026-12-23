"""
Politics attribute definitions.
"""
from enum import Enum

# Local imports
from gabm.abm.attribute import GABMAttributeID, GABMAttribute, GABMAttributeMap


class PoliticsID(GABMAttributeID, Enum):
    UNKNOWN = 0
    VERY_LEFT_WING = 1
    FAIRLY_LEFT_WING = 2
    SLIGHTLY_LEFT_OF_CENTRE = 3
    CENTRE = 4
    SLIGHTLY_RIGHT_OF_CENTRE = 5
    FAIRLY_RIGHT_WING = 6
    VERY_RIGHT_WING = 7
    DONT_KNOW = 8

class Politics(GABMAttribute):
    """A political-spectrum category and its persona description."""

    def __init__(self, politics_id: PoliticsID, description: str):
        super().__init__(politics_id, description)

POLITICS_DESCRIPTIONS: dict[PoliticsID, str] = {
    PoliticsID.UNKNOWN: "unknown",
    PoliticsID.VERY_LEFT_WING: "very left-wing",
    PoliticsID.FAIRLY_LEFT_WING: "fairly left-wing",
    PoliticsID.SLIGHTLY_LEFT_OF_CENTRE: "slightly left-of-centre",
    PoliticsID.CENTRE: "centre",
    PoliticsID.SLIGHTLY_RIGHT_OF_CENTRE: "slightly right-of-centre",
    PoliticsID.FAIRLY_RIGHT_WING: "fairly right-wing",
    PoliticsID.VERY_RIGHT_WING: "very right-wing",
    PoliticsID.DONT_KNOW: "don't know",
}


class SurveyPoliticsMap(GABMAttributeMap):
    """A mapping of survey politics IDs to Politics attributes."""

    def __init__(self):
        super().__init__({
            politics_id: Politics(politics_id, description)
            for politics_id, description in POLITICS_DESCRIPTIONS.items()
        })