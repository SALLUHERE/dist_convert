#dist convert from meter to km and back

ops = input("km or m? ")
value = int(input("valua: "))

if ops == "km":
  print(f"meter: {value * 1000}")
elif ops =="m":
  pass
else:
  print("cant convert!")

