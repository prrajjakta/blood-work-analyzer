
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


class ResultStatus(str, Enum):
    HIGH = "HIGH"
    LOW = "LOW"
    NORMAL = "NORMAL"
    UNKNOWN = "UNKNOWN"


class BloodTestResult(BaseModel):
    """A single result extracted from a laboratory report."""

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
        allow_inf_nan=False,
    )

    test_name: str = Field(min_length=1)
    value: float
    unit: str | None = None
    reference_range: str | None = None
    reference_unit: str | None = None


class ClassifiedBloodTestResult(BloodTestResult):
    """A blood-test result with a Python-generated classification."""

    status: ResultStatus = ResultStatus.UNKNOWN


class BloodWorkReport(BaseModel):
    """Collection of extracted blood-test results."""

    model_config = ConfigDict(extra="forbid")

    results: list[BloodTestResult] = Field(min_length=1)
