"""
Family attribute definitions.
"""

from collections.abc import Mapping
from enum import Enum

# Local imports
from gabm.abm.attribute import GABMAttributeID

class FamilyID(GABMAttributeID, Enum):
    UNKNOWN = 0
    NOT_PARENT = 1
    PARENT = 2

FAMILY_DESCRIPTIONS: dict[FamilyID, str] = {
    FamilyID.UNKNOWN: "unknown",
    FamilyID.NOT_PARENT: "not a parent",
    FamilyID.PARENT: "a parent",
}


def ensure_family_descriptions(
    descriptions: Mapping[FamilyID, str] | None = None,
) -> Mapping[FamilyID, str]:
    """Return the canonical family description mapping."""
    return FAMILY_DESCRIPTIONS if descriptions is None else descriptions