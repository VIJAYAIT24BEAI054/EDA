#pandas is open source software library for the python programming language widely use for data manipulation and analysis 
#it provide powerfull felxible data structure and fuction key features and concepts :
#data structure :pandas works revolve around two primary data structure 
#1.series :one dimesional demision array capable of holding any data type it can be thought of as a single colum of the spread sheet 
# data frame :two dimesional labled data structutre with colums of potentially diifrent types it can be through af a spread sheet or square table 
#data manuplation and analysis:pandas provide extesive functinality for 
# 1) loding and saving data 
# 2) data cleaning
# 3) data transformation
# 4)data aggrigation 
# 5) time series analysis 
#nupy is numeric array liberary panda is built on top of it 
#pandas extends numpy fast efficient multi dimesional array and numeric computation by having labels tabular srtuctutre and higher level functionality for data analytic it uses numpy under the wood to store series and data frame values 
import numpy as np
import pandas as pd
#data = pd.Series([0.24, 0.34, 0.33, 0.23])
#print(data.values)   # NumPy array inside the Series
#print(data.index)    # Index (labels of the elements)
#print(data[2])       # Value at index 2
#print(data[1:4])     # Slice from index 1 to 3
#data=pd.Series([0.24, 0.34, 0.33, 0.23]),
#index=(['a','b','c','d'])
#print(data)
#print(data[0])
#data = pd.Series([0.24, 0.34, 0.33, 0.23]),
#index=([2,3,4])
#print(data[5])
#print(data[0])
#print(data.loc[5])
#print(data.iloc[0])
# data.loc and data.ioloc 

#using dictionary sereis 
population_dict = {
    "california": 38746745,   # fixed spelling
    "india": 4851124,
    "usa": 78444412,
    "uk": 458622456
}
population = pd.Series(population_dict)
print(population["india"])
print(population["california":"uk"])
# we are having two index and 2 index are given 
# data is dictnionary and indises are provided axplicity pandas filter out and reorders dic data to mathc the given index  