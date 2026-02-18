import pandas as pd
from clean_data import clean_data
def test_clean_data():
    df=pd.DataFrame({
        "salary":[10000,None,30000],
        "age":[18.0,19.0,16.0]
    })

    result=clean_data(df)
    assert  result["salary"].isnull().sum()==0 #it acts as a condition or think like exception
                                                 # if any error occurs it shows tets as failed and run other tests
    assert result["age"].dtype=='int64'
    assert result['salary'].astype(int).tolist()==[100000,0,300000] #here salary acts as series it returns bool so i converted that into list to compare
   

test_clean_data()