def count_up_to(n):
    count = 1
    while count <= n:
        yield count
        count += 1


#for i in count_up_to(9):
#    print(i) 


con = count_up_to(4)
print(next(con))    
print(next(con))    
print(next(con))    
print(next(con))    