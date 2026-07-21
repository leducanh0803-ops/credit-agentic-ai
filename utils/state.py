from typing import Any
import pandas as pd
from typing_extensions import TypedDict

class AgentState(TypedDict):
    dataset_path: str
    dataframe: pd.DataFrame

    schema: dict[str,Any] | None
    statistics: dict[str,Any] | None
    missing_values: dict[str,Any] | None
    correlation: dict[str,Any] | None

    report: str | None