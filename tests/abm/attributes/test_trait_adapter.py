"""Tests for CAG survey-ordinal trait-level conversions."""

from cag.abm.attributes.trait import (
    HIGH,
    LOW,
    MODERATE,
    UNKNOWN,
    rescale_1_6,
    rescale_1_7,
)


def test_rescale_1_6_bucket_boundaries():
    assert rescale_1_6(1) == LOW
    assert rescale_1_6(2) == LOW
    assert rescale_1_6(3) == MODERATE
    assert rescale_1_6(4) == MODERATE
    assert rescale_1_6(5) == HIGH
    assert rescale_1_6(6) == HIGH


def test_rescale_1_6_out_of_range_returns_unknown():
    assert rescale_1_6(0) == UNKNOWN
    assert rescale_1_6(7) == UNKNOWN
    assert rescale_1_6(-1) == UNKNOWN


def test_rescale_1_7_bucket_boundaries():
    assert rescale_1_7(1) == LOW
    assert rescale_1_7(3) == LOW
    assert rescale_1_7(4) == MODERATE
    assert rescale_1_7(5) == MODERATE
    assert rescale_1_7(6) == HIGH
    assert rescale_1_7(7) == HIGH


def test_rescale_1_7_out_of_range_returns_unknown():
    assert rescale_1_7(0) == UNKNOWN
    assert rescale_1_7(8) == UNKNOWN
    assert rescale_1_7(-1) == UNKNOWN
