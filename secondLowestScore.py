matrix=[]
for i in range(int(input())):
    name=input()
    score=float(input())
    matrix.append([name,score])

scorelist=[]
for name,score in matrix:
    scorelist.append(score)

new_li=list(set(scorelist))
new_li.sort()

low_score=new_li[1]

names=[]
for name,score in matrix:
    if score==low_score:
        names.append(name)

        
        
    
for i in sorted(names) :
    print(i)
