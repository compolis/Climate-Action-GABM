"""Policy identity and labels for CAG climate-policy opinions."""

from enum import Enum

from gabm.abm.attributes.opinion import OpinionTopicID


class ClimatePolicyID(OpinionTopicID, Enum):
    """Identifier for the six climate policies tracked in the simulation."""

    RENEWABLE_ENERGY = 1
    BAN_FOSSIL_FUEL = 2
    BAN_PETROL_CARS = 3
    GREEN_HOUSING = 4
    CARBON_TAX = 5
    CLIMATE_COMPENSATION = 6

    def __init__(self, policy_id: int):
        super().__init__(policy_id)


ALL_CLIMATE_POLICIES = [
    ClimatePolicyID.RENEWABLE_ENERGY,
    ClimatePolicyID.BAN_FOSSIL_FUEL,
    ClimatePolicyID.BAN_PETROL_CARS,
    ClimatePolicyID.GREEN_HOUSING,
    ClimatePolicyID.CARBON_TAX,
    ClimatePolicyID.CLIMATE_COMPENSATION,
]

PACKAGE_SCOPE = "climate_policy_package"

SURVEY_SHORT_LABELS: dict[ClimatePolicyID, str] = {
    ClimatePolicyID.RENEWABLE_ENERGY: "Accelerate renewable energy roll-out",
    ClimatePolicyID.BAN_FOSSIL_FUEL: "Ban new oil/gas/coal licences",
    ClimatePolicyID.BAN_PETROL_CARS: "Ban new petrol cars by 2030",
    ClimatePolicyID.GREEN_HOUSING: "Green standards for new housing",
    ClimatePolicyID.CARBON_TAX: "Carbon fee and dividend",
    ClimatePolicyID.CLIMATE_COMPENSATION: "Climate compensation for poorer countries",
}
