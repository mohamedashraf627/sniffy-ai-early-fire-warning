import numpy as np
import pandas as pd
import pytest
from src.config import SENSOR_COLUMNS, FEATURE_COLUMNS, MIN_LIVE_ROWS
from src.features import build_features, validate_sensor_frame, DataValidationError

def sample(rows=130):
    data = {c: np.linspace(1, 10, rows) for c in SENSOR_COLUMNS}
    return pd.DataFrame(data)

def test_schema_and_feature_count():
    x = build_features(sample())
    assert len(FEATURE_COLUMNS) == 26
    assert list(x.columns) == FEATURE_COLUMNS
    assert len(x) == 130

def test_warmup_contract():
    with pytest.raises(DataValidationError):
        validate_sensor_frame(sample(MIN_LIVE_ROWS - 1), require_min_rows=True)

def test_missing_sensor_column_is_rejected():
    frame = sample().drop(columns=[SENSOR_COLUMNS[0]])
    with pytest.raises(DataValidationError):
        build_features(frame)

def test_invalid_sensor_values_are_rejected():
    frame = sample()
    frame.loc[0, SENSOR_COLUMNS[1]] = np.nan
    with pytest.raises(DataValidationError):
        build_features(frame)

def test_live_minimum_rows_are_accepted():
    clean = validate_sensor_frame(sample(MIN_LIVE_ROWS), require_min_rows=True)
    assert len(clean) == MIN_LIVE_ROWS
