total_chores=5
original_count=total_chores
print("you have{original_count}chores to finish today!")
completed_count=0
chore_num=1
while chore_num<=total_chores:
    if chore_num==1:
        next_chore="clean your bedroom"
    elif chore_num==2:
        next_chore="do the dusting of whole bungalow"
    elif chore_num==3:
            next_chore="clean the sink's drainage system"
    elif chore_num==4:
            next_chore="clean the washroom's toilet seat"
    else:
           next_chore="make a 10 course continental meal"

    answer=input("have you finished:{next_chore}?yes/no")

    if answer=="yes":
          completed_count+=1
          chore_num+=1
          print("great job! aise hi nauker bane raho")
    else:
          print("okay,finish it fast and check again!")

    print("chores remaining:",total_chores-completed_count) 
    print()

    print("now let's safely peek atan infinite loop............")
    test_value=0
    safety_counter=0
    while test_value<=0:
          print("infinite loop")
          safety_counter+=1
          if safety_counter==3:
                print("(stopping here on purpose)")
                break            
                     