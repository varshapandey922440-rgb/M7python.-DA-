dic={'a':1,'b':2,'c':3}
asc=dict(sorted(dic.items(),key=lambda item:item[1]))
print("ascending",asc)

decs=dict(sorted(dic.items(),key=lambda item:item[1], reverse=True))
print("decsending",decs)