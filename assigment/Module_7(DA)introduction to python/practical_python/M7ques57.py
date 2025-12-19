my_dict = {'a': 10, 'b': 30, 'c': 20, 'd': 40, 'e': 25}

highest_three = sorted(my_dict.values(), reverse=True)[:3]
print(highest_three)