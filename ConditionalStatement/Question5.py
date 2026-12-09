day = input().strip().lower()
if (day=="monday") or (day=="tuesday") or (day=="wednesday") or (day=="thursday") or (day=="friday"):
   print("Yes, Its weekday")
elif(day=="saturday") or (day=="sunday"):
    print("its weekend")
else:
    print("Invalid Day")