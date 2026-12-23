"""
Runtime survey helpers for Climate-Action-GABM agent survey flows.

This module intentionally separates runtime survey orchestration/mapping
concerns from survey-data ingestion in ``cag.io.survey``.
"""

from gabm.abm.survey import execute_two_stage_question

from cag.abm.attributes.opinion_survey import RESPONSE_LABELS, RESPONSE_SCALE

# Mapping from numeric opinion values to survey letters and phrases.
NUMERIC_TO_LETTER = {-3: "A", -2: "B", -1: "C", 0: "D", 1: "E", 2: "F", 3: "G"}

# Mapping from numeric opinion values to human-readable phrases.
_NUMERIC_TO_PHRASE = {
    numeric: label.lower()
    for letter, label in RESPONSE_LABELS.items()
    for numeric in [RESPONSE_SCALE[letter]]
}


def numeric_to_phrase(numeric):
    """Render a centered numeric opinion as a human-readable phrase."""
    return _NUMERIC_TO_PHRASE.get(numeric, str(numeric))


def numeric_to_letter(numeric):
    """Convert a centered numeric opinion (-3..+3) into survey letter A..G."""
    return NUMERIC_TO_LETTER[numeric]


def response_options_block():
    """Return canonical survey response options as newline-separated text."""
    return "\n".join(f"{letter}. {label}" for letter, label in RESPONSE_LABELS.items())


def run_two_stage_question(*, system_prompt, reasoning_prompt, answer_prompt, send,
                           build_answer_system, on_reasoning):
    """CAG adapter around GABM's generic two-stage survey execution."""
    return execute_two_stage_question(
        system_prompt=system_prompt,
        reasoning_prompt=reasoning_prompt,
        answer_prompt=answer_prompt,
        send=send,
        build_answer_system=build_answer_system,
        on_reasoning=on_reasoning,
    )
