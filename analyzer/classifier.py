
import re

from analyzer.schemas import (
    BloodTestResult,
    ClassifiedBloodTestResult,
    ResultStatus,
)


def classify_result(result: BloodTestResult) -> ClassifiedBloodTestResult:
    """Classify a blood-test value using its supplied reference range."""

    # Do not compare values when both units are supplied but differ.
    if result.unit and result.reference_unit:
        if result.unit.casefold() != result.reference_unit.casefold():
            return ClassifiedBloodTestResult(
                **result.model_dump(),
                status=ResultStatus.UNKNOWN,
            )

    reference = result.reference_range

    if not reference:
        return ClassifiedBloodTestResult(
            **result.model_dump(),
            status=ResultStatus.UNKNOWN,
        )

    reference = reference.strip().replace("–", "-").replace("—", "-")

    # One-sided upper limit, e.g. <200
    upper_match = re.fullmatch(r"<\s*(-?\d+(?:\.\d+)?)", reference)

    if upper_match:
        upper = float(upper_match.group(1))
        status = (
            ResultStatus.NORMAL
            if result.value < upper
            else ResultStatus.HIGH
        )

    else:
        # One-sided lower limit, e.g. >40
        lower_match = re.fullmatch(r">\s*(-?\d+(?:\.\d+)?)", reference)

        if lower_match:
            lower = float(lower_match.group(1))
            status = (
                ResultStatus.NORMAL
                if result.value > lower
                else ResultStatus.LOW
            )

        else:
            # Bounded range, e.g. 13.5-17.5
            range_match = re.fullmatch(
                r"\s*(-?\d+(?:\.\d+)?)\s*-\s*(-?\d+(?:\.\d+)?)\s*",
                reference,
            )

            if not range_match:
                status = ResultStatus.UNKNOWN

            else:
                lower = float(range_match.group(1))
                upper = float(range_match.group(2))

                if lower > upper:
                    status = ResultStatus.UNKNOWN
                elif result.value < lower:
                    status = ResultStatus.LOW
                elif result.value > upper:
                    status = ResultStatus.HIGH
                else:
                    status = ResultStatus.NORMAL

    return ClassifiedBloodTestResult(
        **result.model_dump(),
        status=status,
    )
