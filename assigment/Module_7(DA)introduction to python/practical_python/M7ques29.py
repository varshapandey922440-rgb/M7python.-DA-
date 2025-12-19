def list_details(numbers):
    largest=numbers[0]
    smallest=numbers[0]
    total=0

    numbers=[23,35,46,57,42,24]

    for num in numbers:
        if num>largest:
            largest=num
        if num<smallest:
            smallest=num
        total+=num
    return largest,smallest,total

    
    largest,smallest,sum_all=list_details(nums)

    print("largest number",largest)
    print("smallest number",smallest)
    print("total of number",sum_all)
    
