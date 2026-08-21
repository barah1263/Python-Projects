
"""

my_list = [1, 2, 3 ,4 ,5] 

my_tuple = (1, 2, 3 ,6,8)

list_1  = tuple(my_list)
tuple_1 = list(my_tuple)

print(list_1)

"""

days = ("السبت", "الأحد", "الاثنين")
#for day in range(3)
# التكرار باستخدام for loop
for day in days:
    print(day)


print("السبت" in days)

tuple1 = (1, 2, 3)
tuple2 = ("a", "b", "c")

# دمج الـ tuples
combined = tuple1 + tuple2 
print(combined)  # (1, 2, 3, 'a', 'b', 'c')
