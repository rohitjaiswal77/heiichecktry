def find_gm(data) :
    prod = 1 
    for i in data :
        prod = prod * i
     return (prod)**(1/len(data)) 
    
b = [ 6,7,8]
print(fing_gm(b))



# def find_var(data) :
#     mean = sum(data)/len(data)
#     deviation = [ (x - mean )**2 for x in data]
#     variance  = sum ( deviation )/ len(data)
     return varience

# A = [50 ,150 ,205 , 305  ]
# print(find_var(A))

# import numpy as np

# data = [ 50 ,150 ,205 , 305 ]
# varience = np.var(data)
# print( "varience =" , varience )

data = [ 10 , 20 , 30 , 40 }

#range 
 range = max(data)- min(data)

#varience 
var_value = 