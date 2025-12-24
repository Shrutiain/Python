num=int(input())
width=len(bin(num)[2:])
          
for i in range(1,num+1):
    dec=str(i).rjust(width)
    oc=oct(i)[2:].rjust(width)
    he=hex(i)[2:].upper().rjust(width)
    bi=bin(i)[2:].rjust(width)
    print(f"{dec} {oc} {he} {bi}")
