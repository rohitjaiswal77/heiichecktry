def find_mean( data ,freq ) :
    df = [ data[i]* freq[i] for i in range(len(data)) ]
    mean = sum(df)/sum(freq)
    return mean

A = ( 15 , 25 , 35 ,45)
b = ( 5, 8 ,6 ,7 )
print( find_mean( A , b ))
