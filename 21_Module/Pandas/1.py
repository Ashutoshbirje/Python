import pandas as pd

print(pd.__version__)

mydataset = {
  'cars': ["BMW", "Volvo", "Ford"],
  'passings': [3, 7, 2]
}

myvar = pd.DataFrame(mydataset)

print(myvar)

#  Series

a = [1, 7, 2]

myvar = pd.Series(a)

print(myvar)

# dataframe

data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}

#load data into a DataFrame object:
df = pd.DataFrame(data)

print(df) 


# Read CSV 

df = pd.read_csv('data.csv')

print(df.to_string()) 