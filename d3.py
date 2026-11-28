RAMA_height =1.3
RAJA_height=1.7
if RAMA_height>RAJA_height:
   print("RAMA is taller")
else:
  print("RAJA is taller")

  total=float(input("enter total purchase amount: "))
  if total>1000:
        discount=total*0.1
        final_amount=total-discount
        print("final amount to pay:",final_amount)
   else:
      print("no discount applied")
      print("total amount:", total)