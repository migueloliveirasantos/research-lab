import pandas as pd

def load_dataset(file_path):
    """
    Load a dataset from a given file path.

    Args:
        file_path (str): The path to the dataset file.

    Returns:
        pd.DataFrame: A pandas DataFrame containing the loaded dataset.
        """
    try:
        return pd.read_csv(file_path)
    
    except FileNotFoundError as e:
        raise FileNotFoundError(
            f"The file at {file_path} was not found."
        ) from e
    except pd.errors.EmptyDataError as e:
        raise ValueError(
            f"The file at {file_path} is empty."
        ) from e
    
    finally:
        print(f"Attempted to load dataset from {file_path}.")

def inspect_dataset(data):
    """
    Inspect the dataset structure and provide basic information.
    """

    if not isinstance(data, pd.DataFrame):
        raise TypeError("The provided data is not a pandas Dataframe.")

    missing_values = data.isnull().sum().to_dict()

    total_missing = int(sum(missing_values.values()))

    total_cells = data.size

    duplicate_rows = int(data.duplicated().sum())

    if total_cells > 0:
        missing_percentage = (total_missing / total_cells) * 100
    else:
        missing_percentage = 0

    inspection_results = {
        "structure": {
            "columns": data.columns.tolist(),
            "data_types": data.dtypes.astype(str).to_dict(),
            "data_shape": data.shape
        },
        
            "statistics": data.describe(include='all'),

        "quality": {
            "missing_values": missing_values,
            "total_missing_values": total_missing,
            "duplicate_rows": duplicate_rows,
            "percentage_missing_values": missing_percentage
        }
    }

    return inspection_results

