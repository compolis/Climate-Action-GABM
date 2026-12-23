"""Survey-instrument contract for CAG climate-policy opinions."""

from cag.abm.attributes.opinion_policy import ClimatePolicyID


PRO_CLIMATE_INDEX_COLUMN = "ProClimatePolSupp"

SURVEY_COLUMN_MAP: dict[ClimatePolicyID, str] = {
    ClimatePolicyID.RENEWABLE_ENERGY: "page5posttreatment6_1",
    ClimatePolicyID.BAN_FOSSIL_FUEL: "page5posttreatment6_4",
    ClimatePolicyID.BAN_PETROL_CARS: "page5posttreatment6_5",
    ClimatePolicyID.GREEN_HOUSING: "page5posttreatment6_7",
    ClimatePolicyID.CARBON_TAX: "page5posttreatment6_9",
    ClimatePolicyID.CLIMATE_COMPENSATION: "page5posttreatment6_11",
}

SURVEY_QUESTIONS: dict[ClimatePolicyID, str] = {
    ClimatePolicyID.RENEWABLE_ENERGY: (
        "Please say how much you support or oppose government policies that do the following: "
        "Accelerate the roll-out of renewable energy production, (e.g. more offshore and onshore wind parks)"
    ),
    ClimatePolicyID.BAN_FOSSIL_FUEL: (
        "Please say how much you support or oppose government policies that do the following: "
        "Ban new oil/gas/coal licenses"
    ),
    ClimatePolicyID.BAN_PETROL_CARS: (
        "Please say how much you support or oppose government policies that do the following: "
        "Ban the sale of new petrol cars by no later than 2030"
    ),
    ClimatePolicyID.GREEN_HOUSING: (
        "Please say how much you support or oppose government policies that do the following: "
        "Mandate that all new housing developments should have non-fossil fuel heating systems, "
        "roof-top solar panels, high-level of insulation"
    ),
    ClimatePolicyID.CARBON_TAX: (
        "Please say how much you support or oppose government policies that do the following: "
        "Impose a carbon tax on fossil fuel sale and distribute the tax revenues to the public "
        "(i.e. carbon fee and dividend)"
    ),
    ClimatePolicyID.CLIMATE_COMPENSATION: (
        "Please say how much you support or oppose government policies that do the following: "
        "Compensate people in other countries, who are impacted by climate change"
    ),
}

RESPONSE_SCALE: dict[str, int] = {
    "A": -3, "B": -2, "C": -1, "D": 0, "E": 1, "F": 2, "G": 3,
}

RESPONSE_LABELS: dict[str, str] = {
    "A": "Strongly oppose",
    "B": "Somewhat oppose",
    "C": "Slightly oppose",
    "D": "Neutral",
    "E": "Slightly support",
    "F": "Somewhat support",
    "G": "Strongly support",
}


def survey_to_numeric(raw_value: int) -> int:
    """Convert survey 1..7 values to centered -3..+3 values."""
    return raw_value - 4


def numeric_to_survey(numeric_value: int) -> int:
    """Convert centered -3..+3 values back to survey 1..7 values."""
    return numeric_value + 4
