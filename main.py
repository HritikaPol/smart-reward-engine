i=1 #user id
tot=0 #totol reward
while i<=60:
    if i%4==0 and i%6==0:
        if tot+10<=200:
            tot+=10
        i+=1   
    elif i%4==0 or i%6==0:
        if tot+5<=200:
            tot+=5
        i+=1
    else:
        if tot+1<=200:
            tot+=1
        i+=1
print(tot)