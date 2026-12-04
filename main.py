player_name=input("What is your name?")
print ("Welcome", player_name)
score= 0
answer1=input("Which component is known as the brain of the computer?,A. Monitor, B.CPU,C.Keyboard,D.Mouse ")
if answer1== "B":
  print ("Correct answer! :)")
  score= score+1
  print (score)
else :
  print ("Incorrect answer ):")
  print (score)

answer2=input("Which of the following is an example of an output device?, A. Keyboard, B. Mouse, C. Monitor, D. Scanner")
if answer2== "C":
    print ("Correct answer! :)")
    score= score+1
    print (score)
else : 
    print ("Incorrect anwser ):")
    print (score)

answer3=input("What is the main purpose of a primary key in a database?, A. To delete records, B. To uniquely identify each record, C. To store images, D. To sort data alphabetically")
if answer3== "B":
  print ("Correct answer!")
  score= score+1
  print (score) 
else :
  print ("Incorrect answer")
  print (score)

answer4=input("What does LAN stand for?, A. Large Area Network, B. Linked Application Network, C. Long Access Network, D. Local Area Netwwork")
if answer4== "D" :
  print ("Correct answer!")
  score= score+1
  print (score)
else :
  print ("Incorrect answer...")
  print (score)

answer5=input("Which of the following is an example of system software, A.Windows Operating System, B.Google chrome, C.Microsoft word, D.Microsoft Powerpoint")
if answer5== "A":
  print ("Correct answer! :)")
else : 
  print ("Incorrect answer ):")
  print (score)

print ("Your final score is", score, "out of 5")
if score <= 2:
  print ("Keep practising")
elif score <= 4:
  print ("Good job!")
else : 
  print ("Excellent! Perfect score!")
   
