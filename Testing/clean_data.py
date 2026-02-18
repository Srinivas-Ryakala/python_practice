import pandas as pd

def clean_data(df):
    df["salary"] = df["salary"].fillna(0)
    df["salary"] = df["salary"] * 10
    df["age"] = df["age"].astype(int)
    assert df['salary'].isnull().sum()==0
    return df