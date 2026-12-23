"""Opinion calculations for CAG climate-policy simulations."""

from cag.abm.attributes.opinion_survey import numeric_to_survey


def compute_package_index(numeric_values: list[int], centered: bool = True) -> float:
    """Average policy responses into a package-level support index."""
    if not numeric_values:
        raise ValueError("numeric_values must contain at least one response")
    if centered:
        return sum(numeric_values) / len(numeric_values)
    survey_values = [numeric_to_survey(value) for value in numeric_values]
    return sum(survey_values) / len(survey_values)


def clamp_opinion_shift(previous: int, new: int, max_shift: int = 1) -> int:
    """Clamp opinion changes to a maximum per-step shift."""
    if max_shift < 0:
        raise ValueError(f"max_shift must be non-negative, got {max_shift}")
    shift = new - previous
    clamped_shift = max(min(shift, max_shift), -max_shift)
    return previous + clamped_shift


def ordinal_score(llm_numeric: int, real_numeric: int, scale_min: int = -3, scale_max: int = 3) -> float:
    """Compute distance-based ordinal accuracy in [0.0, 1.0]."""
    max_distance = scale_max - scale_min
    if max_distance == 0:
        return 1.0 if llm_numeric == real_numeric else 0.0
    distance = abs(llm_numeric - real_numeric)
    return 1 - (distance / max_distance)
