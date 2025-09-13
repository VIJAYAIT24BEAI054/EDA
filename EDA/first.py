import numpy as np
np.random.seed(0)
xl=np.random.randint ( 10, size=6)
print("For x1 array")
print(xl)
print(xl.ndim)
print(xl.shape)
print(xl.size)
print(xl.dtype)
print(xl.itemsize)
print(xl.nbytes)

x2=np.random.randint ( 10,size=(3,4))
print("For x2 array")
print(x2)
print(x2.ndim)
print(x2.shape)
print(x2.size)
print(x2.dtype)
print(x2.itemsize)
print(x2.nbytes)

x3=np.random.randint( 10,size=(3,4,5))
print("For x3 array")
print(x3.ndim)
print(x3.shape)
print(x3.size)
print(x3.dtype)
print(x3.itemsize)
print(x3.nbytes)
print(x3)
print(x3)
#to create copy .copy fuction is used 

#re shaping of the array 
# other fuction to creati g arry
#arreage fucntion  is used to creating sequence even the space value within the givn interval
grid=np.arange(1,10).reshape((3,3))
print(grid)
grid1=np.array([1,2,3,4,5,6,7])
print(grid1)
print(grid1.reshape((7,1)))
#grid1[:,np.newaxis,:]
# array function create nd array object and it is core data structure of number 
#re shape fuction is used to create a new view of the array with specfic dimension but the data remains same the size of the intial array must match the size of reshape array 
#reshape fuction use a no copy view with it is use for coverting 1d arry 2d row or cloum arry matrix 
#np.newaxis is used to add new dimesion to an existing array it can be added to row vector or colum vector in case of in case of 1d array 

#array concatination fuction used to canctinate arrays accross diffrent axis by default cancatination take place vertically that is row wise and the value of acxis is 0 for orizatal axis value can be change to 1
#splitt fuc is used foe div the array into multiple sub array 
#cancatination will do add 
#x=np.array([1,2,3])
#y=np.array([3,2,1])
#z=np.array([4,5,6])
#np.concatenate([x,y,z])

#d2=np.random.randint(10,size=(3,4))
#np.concatenate([d2,d2])#row wise or vertically
#np.concatenate([d2,d2],axis=1)#cloum wise or horizotaly
#np.vstack([x,d2])
#np.hstack([x,d2])

#x1=np.array([1,2,3,4])
#D2=np.random.randint(10,size=(3,4))
#np.vstack([x,d2])
#np.hstack([x,d2])
#np.hstack([D2,x1.reshape(-1,1)])

#x2=[1,2,3,4,5,6,7,8]
#a,b,c=np.split(x2,[3,5],axis=1)
#print(a)
#print(b)
#print(c)
#array1=np.arange(16).reshape((4,4))
#a1,a2=np.vsplit(array1,[2])
#b1,b2=np.vsplit(array1,[2])
#b1,b2=np.hsplit(array1,[2])
##print(a1,a2)
#print(b1,b2)
#print(array1)
#bstack and h stack fuction are use for concatinating array of mix dimesion where d stack stand for vertical stack which will increase the no of row and h stack is horizatal  stack which increase the no of cloums
# first argument 
#1.split
#2.endisus 
#first will be from 3 to 4 and sec will be from 5 to siz eof the array 
#vsplit and hsplit 
#quick sort time complexity On(logn) (partition algorithm how its work)
# sorting 
x=np.array([3,5,6,1,2])
np.partition(x,4)
#np.partition(x,4, axis=1)
np.argpartition(x,4)
#x.argsort()
#print(x)
#rand=np.random.RandomState(2)
#x=rand.randint(0,10,(4,6))
#print(x)
#np.sort(x,axis=0)
#np.sort(x,axis=1)


# k nearest neighbour 
# rander plots in line in notebook or else a seperate window will open 
# in is for styling the chart creating using matploatlib  it is lib build top of matploatlib
# it will create scatter ploat for the all the x and s cordinate  s is size of each point in scatter ploat 

x=np.random.rand(10,2)
print(x)
%matplotlib inline
import matplotlib.pyplot as plt
import seaborn;seaborn.set()
plt.scatter(x[:,0],x[:,1],s=20)
# it will create new axis for the x corrdinate and new axis for the y corrdinate
dist_sq=np.sum((x[:,np,newaxis,:]-x[np.newaxis,:,:])**2,axis=-1)
 #the size of x is 10*2
# 