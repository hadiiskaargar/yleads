import pandas as pd
from typing import List
from ..models.lead import Company


def save_csv(items: List[Company], path: str) -> None:
    """
    Save a list of Company models to a CSV file.

    Args:
        items (List[Company]): List of Company objects
        path (str): Output file path
    """
    # Convert list of Pydantic models to list of dicts
    rows = [i.model_dump() for i in items]

    # Create DataFrame and export to CSV
    df = pd.DataFrame(rows).fillna("")
    df.to_csv(path, index=False)
