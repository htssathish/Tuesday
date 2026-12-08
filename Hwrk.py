a=[1,5,66,8,9,9.,10]
a=sum(a)
print(a)
a=[85,98,56,74,55,6,45]
b=[45,67,77,34,23,59]
print(a[2],b[5])

x=[768,908,456,444,234]
x[1]=5
print(x)

D1=["Senoir","Administration","House Keeping","Maintainence"]
D2=["IT","Forensic","Civil","Stationary"]
D1[2]=("Verb")
print(D1,D2)

L1=["Arun","Denis","Ethan","Senorita"]
L2=["Wasin","Segirat","Euporphia","Quisr"]
L1[0:4]=["Top"]
L2[0:4]=["Superb"]

print(L1,L2)

Name=["Wasin","Segirat","Euporphia","Quisr"]
Name.remove("Wasin")
print(Name)

W=["Dert","Haeri","Jonathan","Marsh","Cuby","Dert","Cuby","Haeri"]
G=[]
for K in W:
	if K not in G:
		G.append(K)
print(G)


Q=[25,35,58,25,98,66,25,88,66,35]
T=[]
for X in Q:
	if X not in T:
		T.append(X)
print(T)

print(sum(T))