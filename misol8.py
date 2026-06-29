a,b=map(int,input("sonllarni kiriting: ").split())
kop=1
for son in range(a,b):
    kop*=son
print(kop)