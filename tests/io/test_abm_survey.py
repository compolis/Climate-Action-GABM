"""Focused tests for cag.abm.survey runtime helpers."""

from types import SimpleNamespace
from unittest import mock

from cag.abm.attributes.opinion_survey import RESPONSE_LABELS, RESPONSE_SCALE
from cag.abm.survey import (
    NUMERIC_TO_LETTER,
    numeric_to_letter,
    numeric_to_phrase,
    response_options_block,
    run_two_stage_question,
)


class TestSurveyMappings:

    def test_numeric_to_letter_matches_exported_map(self):
        for numeric in range(-3, 4):
            assert numeric_to_letter(numeric) == NUMERIC_TO_LETTER[numeric]

    def test_numeric_to_phrase_matches_response_labels(self):
        for letter, label in RESPONSE_LABELS.items():
            numeric = RESPONSE_SCALE[letter]
            assert numeric_to_phrase(numeric) == label.lower()

    def test_numeric_to_phrase_falls_back_to_string_for_unknown_values(self):
        assert numeric_to_phrase(99) == "99"

    def test_response_options_block_contains_all_letter_label_lines(self):
        block = response_options_block()
        lines = block.splitlines()
        assert len(lines) == len(RESPONSE_LABELS)
        for letter, label in RESPONSE_LABELS.items():
            assert f"{letter}. {label}" in lines


class TestTwoStageAdapter:

    @mock.patch("cag.abm.survey.execute_two_stage_question")
    def test_run_two_stage_question_forwards_named_arguments(self, mock_exec):
        expected = SimpleNamespace(answer="D")
        mock_exec.return_value = expected

        payload = dict(
            system_prompt="sys",
            reasoning_prompt="r",
            answer_prompt="a",
            send=mock.Mock(),
            build_answer_system=mock.Mock(),
            on_reasoning=mock.Mock(),
        )
        result = run_two_stage_question(**payload)

        assert result is expected
        mock_exec.assert_called_once_with(**payload)
