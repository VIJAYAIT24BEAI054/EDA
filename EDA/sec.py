import numpy as np

name = ['ALICE', 'BOB', 'CATHY', 'DAVE']
age = [20, 45, 37, 29]
weight = [55.0, 85.4, 68.0, 61.2]
# structure data provide iffecient storage for compond extra heniouus data when we have seperate data will using structure
# Structured array with correct dtype
data = np.zeros(4, dtype={'names': ('name', 'age', 'weight'),
                          'formats': ('U10', 'i4', 'f8')})

# Fill the structured array
data['name'] = name
data['age'] = age
data['weight'] = weight

print(data)
print(data.dtype)
#uni code string of length 10
#i4 4 bytes integer
#f8 8 byte code
print(data)
data['name']
data[0]
data[-1]['name']
data[data['age']<30]['name']

#creating structure array
#strucutre array it can use in dictory in list of tuples
np.dtype({'names':('name','age','weight'),'formats':('U10','i4','f8')})
np.dtype({'names':('name','age','weight'),'formats':((np.str_,10),np.int32, np.float32)})
np.dtype([('name','U10'),('age','i4'),('weight','f8')])
np.dtype('S10,i4,f8')
#STRING TYPE VS PYTHON /NUMPY 
#tr type or consistence sizes they are explises for ex : u10 ,i4,f8
#python these are platform dependent default 
#it is for multi byte data like integer and float and it descirbe byte oreder
#1 little endian:# which will put list significant bye first
#2 big endian:most significant byte first
tp=np.dtype([('id','i8'),('mat','f8',(3,3))])
x=np.zeros(1,dtype=tp)
print(x[0])
print(x['mat'][0])
