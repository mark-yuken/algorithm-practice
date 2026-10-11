def sort(lst):
    if len(lst)==0:
        return lst
    pivot=lst[0]
    left=[i for i in lst if i<pivot]
    right=[i for i in lst if i>pivot]
    return sort(left)+[pivot]+sort(right)
print(sort([2,3,1,4,5,6]))
