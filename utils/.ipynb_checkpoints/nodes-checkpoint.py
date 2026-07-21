from pathlib import Path
import pandas as pd
from state import AgentState


def read_dataset(file_path: str, **kwargs) -> pd.DataFrame:
    """
    Detect a data file's type by extension and load it with the
    appropriate pandas reader.

    Parameters
    ----------
    file_path : str
        Path to the data file.
    **kwargs
        Extra keyword arguments forwarded to the underlying pandas
        read_* function (e.g. sep=';', sheet_name=0, encoding='utf-8').

    Returns
    -------
    pd.DataFrame
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    ext = path.suffix.lower()

    readers = {
        ".csv": pd.read_csv,
        ".tsv": lambda p, **kw: pd.read_csv(p, sep="\t", **kw),
        ".xlsx": pd.read_excel,
        ".xls": pd.read_excel,
        ".json": pd.read_json,
        ".parquet": pd.read_parquet,
        ".feather": pd.read_feather,
        ".pkl": pd.read_pickle,
        ".pickle": pd.read_pickle,
        ".h5": pd.read_hdf,
        ".hdf5": pd.read_hdf,
        ".orc": pd.read_orc,
        ".txt": lambda p, **kw: pd.read_csv(p, sep=None, engine="python", **kw),
    }

    reader = readers.get(ext)

    if reader is None:
        raise ValueError(
            f"Unsupported file type '{ext}'. Supported: {sorted(readers)}"
        )

    return reader(path, **kwargs)

def load_dataset_node(state:AgentState) -> AgentState

    path = Path(state['dataset_path'])
    if not path.exist()
        raise FileNotFoundError(path)
    df = read_dataset(path)

    state['dataframe'] = df