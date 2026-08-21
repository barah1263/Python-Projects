# -*- coding: utf-8 -*-
"""
Created on Tue Jul  7 14:18:56 2026

@author: PC
"""


books = []

while True:
    print("\n===== نظام إدارة المكتبة =====")
    print("1- إضافة كتاب")
    print("2- عرض الكتب")
    print("3- البحث عن كتاب")
    print("4- حذف كتاب")
    print("5- خروج")

    choice = input("اختر رقم العملية: ")

    if choice == "1":
        book = input("أدخل اسم الكتاب: ")
        books.append(book)
        print(" تمت إضافة الكتاب.")

    elif choice == "2":
        if len(books) == 0:
            print(" لا توجد كتب في المكتبة.")
        else:
            print("\nقائمة الكتب:")
            for i, book in enumerate(books, start=1):
                print(i, "-", book)

    elif choice == "3":
        search = input("أدخل اسم الكتاب للبحث: ")

        if search in books:
            print(" الكتاب موجود.")
        else:
            print(" الكتاب غير موجود.")

    elif choice == "4":
        delete = input("أدخل اسم الكتاب المراد حذفه: ")

        if delete in books:
            books.remove(delete)
            print(" تم حذف الكتاب.")
        else:
            print(" الكتاب غير موجود.")

    elif choice == "5":
        print("شكراً لاستخدام نظام المكتبة.")
        break

    else:
        print(" اختيار غير صحيح.")