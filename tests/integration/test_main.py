import os
from main import df

def test_dataframe_not_empty():
    assert not df.empty

def test_dataframe_has_expected_columns():
    expected_columns = {"userId", "id", "title", "body"}
    assert expected_columns.issubset(df.columns)

def test_csv_file_created():
    assert os.path.exists("data/vendas.csv")
