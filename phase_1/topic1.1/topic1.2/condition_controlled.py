c = int(input("classes held"))
a = int(input("classes attended"))  

attendance= a/c*100
print(attendance)
extra_classes = 0
if attendance<75:
 while attendance<75:
    c +=1
    a +=1
    extra_classes +=1
    attendance = a/c*100
 print(f"clsses required for 75 is : {extra_classes}")
else:
  print("no classes required")
    
