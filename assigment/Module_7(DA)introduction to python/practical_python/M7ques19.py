a= input("Enter a sentence:")
words=a.lower().split()
#spilt seperate words and lower will not make it case sensitive
for word in words:
   print(word,":",words.count(word))

