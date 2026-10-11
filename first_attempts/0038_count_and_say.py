import time

def code_of_length_of_route(s):
    s=s+"#"
    result=""
    counter=1
    for i in range(1,len(s)):
        if s[i]==s[i-1]:
            counter+=1
        else:
            result+=(f"{counter}"+s[i-1])
            counter=1
    return result
def countandsay(n):
    if n==1:
        return "1"
    return code_of_length_of_route(countandsay(n-1))
n=int(input())
start=time.time()
print(countandsay(n))
end=time.time()
print(f"This code has been running for {end-start} seconds")