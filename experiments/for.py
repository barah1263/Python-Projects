# -*- coding: utf-8 -*-
"""
Created on Tue Jun 30 14:50:48 2026

@author: PC
"""


def calculate_total(account,economy,counting,policy,management,arab,culture):
    total = account+economy+counting+policy+management+arab+culture
    return total


def calculate_average(total):
    average = total / 2
    return average

# دالة لتحديد التقدير
def get_grade(average):
    if average >= 90:
        return "ممتاز"
    elif average >= 80:
        return "جيد جداً"
    elif average >= 70:
        return "جيد"
    elif average >= 60:
        return "مقبول"
    else:
        return "راسب"



print("===== نظام نتائج الطلاب =====")

student_name = input("أدخل اسم الطالب: ")

account= float(input("أدخل الدرجة المحاسبة : "))
economy= float(input("أدخل الدرجة  الأقتصاد: "))
counting=float(input("أدخل الدرجة الأحصاء :"))
policy= float (input("أدخل درجة السياسة :"))
management=float (input("أدخل درجة الأدرة :"))
arab= float (input ("أدخل درجة العربي :"))
culture=float(input(" أدخل درجة الثقافة:"))

total = calculate_total(account,economy,counting,policy,management,arab,culture)
average = calculate_average(total)
grade = get_grade(average)

print("\n------ النتيجة ------")
print("اسم الطالب:", student_name)
print("المجموع:", total)
print("المتوسط:", average)
print("التقدير:", grade)


if average >= 60:
    print("النتيجة: ناجح")
else:
    print("النتيجة: راسب")


print("\nجاري طباعة رسالة التهنئة...")

for i in range(3):
    print("أحسنت يا", student_name)

print("انتهى البرنامج.")

