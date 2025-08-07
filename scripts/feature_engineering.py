import pandas as pd

def features(df):
    df['Gender'] = df['Gender'].apply(
        lambda x : x.lower()
    )
    ##one Hot encoding using it for categorical variable  binary 0/1 convert
    df = pd.get_dummies(df, columns = ['Gender'], prefix = 'Gender', dtype = int)

    return df