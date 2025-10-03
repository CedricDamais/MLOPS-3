import joblib
import os
import pandas as pd


def load_model(model_path: str) -> any:
    """
    Load a machine learning model from a specified file path.
    return the loaded model.
    """
    return joblib.load(model_path)

def predict(model: any, input_data: pd.DataFrame) -> float:
    """Return a single house price prediction from the provided model.

    Parameters
    ----------
    model : Any
        A scikit-learn-like model with a `predict` method.
    size : int
        House size in square meters.
    nb_rooms : int
        Number of rooms in the house.
    garden : int
        Whether the house has a garden (0 or 1).

    Returns
    -------
    float
        The predicted house price.
    """
    df = input_data
    pred = model.predict(df)
    return float(pred[0])
