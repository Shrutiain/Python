k='kodnestn'
new_li=list(k)
for ind,ele in enumerate(new_li):
    if ele=='n':
        new_li[ind]='m'
print(new_li)
k=''.join(new_li)
print(k)
