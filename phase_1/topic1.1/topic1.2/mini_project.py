classes = int(input("enter the class held"))
attended= int(input("enter the classes attended"))
extra_classes=0
bunk=0
attendance_per=attended/classes*100
print(attendance_per)
if attendance_per<75:
  while attendance_per<75:
    classes +=1
    attended +=1
    extra_classes +=1
    attendance_per=attended/classes*100
  print(f"classses to attend:{extra_classes}")
elif attendance_per>75:
  while attendance_per>75:
    classes+=1
    
    bunk +=1
    attendance_per=attended/classes*100
  print(f"classes to bunk:{bunk}")

internal=int(input("enter the internal marks"))
grade_required = (input("enter the grade required"))



if grade_required=="a_grade":
  print("marks requred for A grade is 90 out of 100")
elif grade_required=="b_grade":
  print("marks requred for B grade is 80 out of 100")  
else:
    print("for c grade 70 out off 100")

                  





