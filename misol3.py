a,b=map(int,input("Sonni kiriting: ").split())

count=0
for son in range(b-1,a,-1):
    print(son)
    count+=1
print("siz kiritgan sonlarorasidagi butun sonlar soni: ",count)