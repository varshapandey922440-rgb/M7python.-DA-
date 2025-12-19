string=['abc','ac','vh','aaca','bshb','a','b','c','bb','aa']
count=0
for word in string:
    if len(word)>=2 and word[0]==word[-1]:
        count=count+1

    print("number of matching string:",count)