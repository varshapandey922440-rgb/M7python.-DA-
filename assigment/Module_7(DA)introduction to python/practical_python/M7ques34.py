def common_member(list1,list2):
    return bool(set(list1) and set(list2))
print(common_member([1,2,3,4,5],[2,4,5,7,8,]))