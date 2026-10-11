def accountMerge(accounts):
    email_to_idx={}#记录email所属的list的index
    idx_to_email={}
    parent=[i for i in range(len(accounts))]
    def find(node):
        if node==parent[node]:
            return node
        parent[node]=find(parent[node])
        return parent[node]
    def union(i,j):
        root_i=find(i)
        root_j=find(j)
        if root_i!=root_j:
            parent[root_i]=root_j
    for i in range(len(accounts)):
        for email in accounts[i][1:]:
            if email not in email_to_idx:
                email_to_idx[email]=i
            else:
                union(i,email_to_idx[email])
    for email, idx in email_to_idx.items():
        root_idx=find(idx)
        if root_idx in idx_to_email:
            idx_to_email[root_idx].append(email)
        else:
            idx_to_email[root_idx]=[email]
    res=[]
    for idx,email_list in idx_to_email.items():
        email_list.sort()
        res.append([accounts[idx][0]]+email_list)
    return res

