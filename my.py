# # ----
# def internetMedia(media:dict,file: list):
#     for i in file:
#         if "." in i:
#             ext=""
#             for j in range(len(i)-1,0,-1):
#                 if i[j]==".":
#                     break
#                 ext=i[j]+ext
#             # print(ext)
#             if ext in media.keys():
#                 print(media[ext])
#             else:
#                 print('unknown')
#         else:
#             print("unknown")

# d={
#     "html":"text/html",
# 'htm': 'text/html',
# 'png':'image/png',
# 'svg' :'image/svg+xml',
# 'txt' :'text/plain'
# }
# l=['index.html',
# 'this.file.has.lots.of.dots.txt','nodotsatall',
# 'virus.exe',
# 'dont.let.the.png.fool.you','case.matters.TXT']

# # internetMedia(d,l)
# n,q= map(int,input().split())
# media={}
# for i in range(n):
#     k,v=input().split()
#     media[k]=v
# file=[]
# for i in range(q):
#     a=input().strip()
#     file.append(a)

# print(media)
# print(file)
# cook your dish here
# t= int(input())
# l=[]
# for i in range(t):
#     a=input().strip()
#     if a in l:
#         l.remove(a)
#     l.insert(0,a)
# l=['WINE', 'TERMINAL', 'GIMP', 'NAUTILUS', 'FIREFOX', 'GEDIT']
# l2=['NAUTILUS', 'FIREFOX', 'GEDIT', 'FIREFOX', 'NAUTILUS', 'WINE', 'GIMP', 'TERMINAL', 'WINE']


# new=dict.fromkeys(l2[::-1])
# ans="".join(i[-2:] for i in l)
# print(ans)

# a="tommarvoloriddle"
from collections import Counter
# a1=Counter(a)
# a2="lllord"
# a22=Counter(a2)
# print(a1)
# t= int(input())
# for i in range(t):
#     a,b=input().split()
#     new=a+b
#     new1=Counter(new)
#     noChild=int(input())
#     flag=0
#     for i in range(noChild):
#         a=input()
#         new2=Counter(a)
#         for _ in new2.keys():
#             if _ in new1.keys():
#                 if new2[_]>new1[_]:
#                     flag+=1
#                     break
#             else:
#                 flag+=1
#                 break
#     if flag==0:
#         print('yes')
#     else:
#         print('no')
# # for i in a22.keys():
# #     if i in a1.keys():
# #         if a22[i]<a1[i]:
            
# #             pass
# #         else:
# #             print("no")
# # print("yes")
n=3
m=6
# # cook your dish here
# t= int(input())
# for i in range(t):
# n,m=map(int,input().split())
# if m not in range(n,(n*3)+1):
#     print("NO")
# else:
#     while(n>0):
#         if n==m:
#             m=m-1
#         else:
#             m=m-3
#         n-=1
#     if m<0:
#         print("no")
#     else:
#         print("yes")

# n=[1,5,9,15]
# l=4
# new=[]
# for i in range(0,l-1):
#     new.append(n[i+1]-n[i])
# m=min(new)
# flag=0
# for i in new:
#     if i%m!=0:
#         flag=1
#         break
# if flag==0:
#     ans=0
#     for i in new:
#         ans+=((i//m)-1)
#     print(ans)
# else:
#     flag=0
#     while(m>0):
#         for i in new:
#             if
# t= int(input())
# for i in range(t):
#     n=int(input())
#     a=list(map(int,input().split()))

# s=[1,1,1]
# ans=0
# z=0
# o=0
# for j in s:
#     if j==0:
#         z+=1
#     else:
#         o+=1
#     if z<o:
#         ans+=1
# print(ans)
# t= int(input())
# for i in range(t):
#     n=int(input())
#     s=list(map(int,input().split()))
#     ans=0
#     z=0
#     o=0
#     for j in s:
#         if j==0:
#             z+=1
#         else:
#             o+=1
#         if z<o:
#             ans+=1
#     print(ans)
# c,min(c),0,a
# def f(c,cost,a):
#     if len(c)==0:
#         return cost
#     if len(c)==1:
#         return cost+(c[0]*a[0])
#     m=min(c)
#     for j in range(len(c)):
#         if c[j]==m:
#             break
#     cost=cost+sum(a[j:]*m)
#     newa=a[:j]
#     newc=c[:j]
#     return f(newc,cost,newa)
# print(f([10,4,7,5,3],0,[1,1,1,1,1]))
# print(f([1,2],0,[4,2]))

# print(3^1+0^3)

# c="lord voldemort"
# c1=Counter(c)
# p1=Counter(p)
# def fn(c:dict,p:dict):
#     for i in c.keys():
#         if i in p.keys():
#             if p[i]<c[i]:
#                 return "NO"
#         else:
#             return "NO"
#     return "yes"

# print(fn(c1,p1))
# # print(c1.keys())
# # print(p1.keys())
# # print(c1['o'])
# aaa="".join(c)
# print(aaa)
# p="tommarvoloriddle"
# p=p.replace("m","")
# print(p)
t=int(input())
for i in range(t):
    n,m=map(str,input().split())
    par=n+m
    noc=int(input())
    name=""
    for i in range(noc):
        name+=input()
    res=True
    for char in name:
        if char in par:
            par=par.replace(char,"",1)
        else:
            res=False
    print("yes" if res else "no")

# cook your dish here
for i in range(int(input())):
    p,m=map(str,input().split())
    par = p+m
    name=""
    for i in range(int(input())):
        name += input()
    res=True
    for char in name:
        if char in par:
            par = par.replace(char, "", 1)
        else:
            res=False
    print("YES" if res else "NO")
    