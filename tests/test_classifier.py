
import pytest

from analyzer.classifier import classify_result
from analyzer.schemas import BloodTestResult, ResultStatus


@pytest.mark.parametrize(
    ("value", "reference_range", "expected"),
    [
        (10.5, "13.5-17.5", ResultStatus.LOW),
        (15.1, "13.5-17.5", ResultStatus.NORMAL),
        (18.0, "13.5-17.5", ResultStatus.HIGH),
        (238, "<200", ResultStatus.HIGH),
        (180, "<200", ResultStatus.NORMAL),
        (36, ">40", ResultStatus.LOW),
        (45, ">40", ResultStatus.NORMAL),
        (70, "70-99", ResultStatus.NORMAL),
        (99, "70-99", ResultStatus.NORMAL),
        (50, None, ResultStatus.UNKNOWN),
        (50, "invalid", ResultStatus.UNKNOWN),
        (50, "100-20", ResultStatus.UNKNOWN),
        (15.1, "13.5–17.5", ResultStatus.NORMAL),
    ],
)
def test_classify_result(value, reference_range, expected):
    result = BloodTestResult(
        test_name="Test",
        value=value,
        reference_range=reference_range,
    )

    classified = classify_result(result)

    assert classified.status == expected


def test_classification_preserves_original_result():
    result = BloodTestResult(
        test_name="Hemoglobin",
        value=15.1,
        unit="g/dL",
        reference_range="13.5-17.5",
    )

    classified = classify_result(result)

    assert classified.test_name == "Hemoglobin"
    assert classified.value == 15.1
    assert classified.unit == "g/dL"
    assert classified.status == ResultStatus.NORMAL



def test_mismatched_units_return_unknown():
    result = BloodTestResult(
        test_name="Glucose",
        value=5.2,
        unit="mg/dL",
        reference_range="3.5-5.0",
        reference_unit="mmol/L",
    )

    classified = classify_result(result)

    assert classified.status == ResultStatus.UNKNOWN


def test_matching_units_allow_classification():
    result = BloodTestResult(
        test_name="Glucose",
        value=92,
        unit="mg/dL",
        reference_range="70-99",
        reference_unit="mg/dL",
    )

    classified = classify_result(result)

    assert classified.status == ResultStatus.NORMAL