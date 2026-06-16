print("enter marks obtained in 5 subjects: ")
markone = int (input())
marktwo =int (input())
markthree = int (input())
markfour =int (input())
markfive=int (input())
TOTAL = markone+marktwo+markthree+markfour+markfive
avg = TOTAL/5
if avg>=91 and avg<100:
   print(" YOUR GRADE IS  A1")
elif avg>=81 and avg<91:
   print("YOUR GRADE IS  A2")
elif avg >=71 and avg<81:
   print("YOUR GRADE IS B1")
elif avg >=61 and avg<71:
   print("YOUR GRADE IS B2")
elif avg >=51 and avg<61:
   print("YOUR GRADE IS C1")
else:
   print("INVALID INPUT!")