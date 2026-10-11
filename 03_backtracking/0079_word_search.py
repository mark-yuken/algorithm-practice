from operator import contains
from os import WCONTINUED


def WordSearch(board,word):
    m,n=len(board),len(board[0])
    used=[[False for i in range(n)] for j in range(m)]
    def backtrace(i,j,ptr):
        if i not in range(m) or j not in range(n):
            return False
        if ptr==len(word):
            return True
        if board[i][j]!=word[ptr] or used[i][j]:
            return False
        used[i][j]=True
        res=backtrace(i+1,j,ptr+1) or backtrace(i-1,j,ptr+1) or backtrace(i,j-1,ptr+1) or backtrace(i,j+1,ptr+1)#DFS深度优先搜索
        used[i][j]=False
        return res
    result=False
    for i in range(m):
        for j in range(n):
            if backtrace(i,j,0):
                result=True
    return result
print(WordSearch([["A","B"],["C","D"]],"ABCD"))
def WordSearch_iter(board,word):
    m, n = len(board), len(board[0])
    used = [[False for i in range(n)] for j in range(m)]
    result=False
    for i in range(m):
        for j in range(n):
            ret=False
            stack=[(i,j,0,0)]
            while stack:
                x,y,ptr,state=stack.pop()
                if state==0:
                    if x not in range(m) or y not in range(n):
                        ret=False
                        continue
                    if ptr==len(word):
                        ret=True
                        continue
                    if board[x][y] != word[ptr] or used[x][y]:
                        ret=False
                        continue
                    used[x][y]=True
                    stack.append((x,y,ptr,1))
                    stack.append((x+1,y,ptr+1,0))
                elif state==1:
                    if ret:
                        ret=True
                        used[x][y] = False
                        continue
                    else:
                        stack.append((x,y,ptr,2))
                        stack.append((x-1,y,ptr+1,0))
                elif state==2:
                    if ret:
                        ret = True
                        used[x][y] = False
                        continue
                    else:
                        stack.append((x, y, ptr, 3))
                        stack.append((x, y-1, ptr + 1, 0))
                elif state==3:
                    if ret:
                        ret = True
                        used[x][y] = False
                        continue
                    else:
                        stack.append((x, y, ptr, 4))
                        stack.append((x , y+1, ptr + 1, 0))
                elif state==4:
                    if ret:
                        ret = True
                        used[i][j] = False
                        continue
                    used[x][y]=False
            if ret:
                result=True
    return result
