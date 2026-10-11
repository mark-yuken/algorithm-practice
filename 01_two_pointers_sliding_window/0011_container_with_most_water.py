def Mostwater(height):
    maxi=0
    lptr=0
    rptr=len(height)-1
    while lptr<=rptr:
        temp=(rptr-lptr)*min(height[lptr],height[rptr])
        maxi=max(maxi,temp)
        if height[lptr]<height[rptr]:
            lptr+=1
        else :
            rptr-=1
    return maxi
height=list(map(int,input('input a series of number with blank:').split(',')))
print(Mostwater(height))