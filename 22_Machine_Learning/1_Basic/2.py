import pandas as pd

df = [[1,2,3,4,5,6,7,8,9,10],
      [1,2,3,4,5,6,7,8,9,10]]

df = pd.DataFrame(df)

# size of data (col , row)
print(df.shape)

# top 5 records of data
print(df.head())
print(df.sample())

# Data type of column
print(df.info())

# check for missing value
print(df.isnull().sum())

# Math description
print(df.describe())

# Check for duplication
print(df.duplicated().sum())

# Correlation
print(df.corr())
