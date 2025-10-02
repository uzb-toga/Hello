# 1.math modulidan foydalanib, kvadrat ildizni hisoblash.
import math

son = 25
ildiz = math.sqrt(son)

print("Kvadrat ildiz:", ildiz)

# 2.random modulidan foydalanib, tasodifiy elementni tanlash.
import random

elementlar = [10, 20, 30, 40, 50]
tanlangan = random.choice(elementlar)

print("Tasodifi Raqamlar:", tanlangan)

# 3.datetime modulidan foydalanib, foydalanuvchining tug‘ilgan sanasidan yoshini hisoblash.
import datetime

tugilgan_sana_str = input("Tug‘ilgan sanangizni kiriting (yyyy-mm-dd formatda): ")

tugilgan_sana = datetime.datetime.strptime(tugilgan_sana_str, "%Y-%m-%d").date()

bugun = datetime.date.today()

yosh = bugun.year - tugilgan_sana.year

if (bugun.month, bugun.day) < (tugilgan_sana.month, tugilgan_sana.day):
    yosh -= 1

print(f"Sizning yoshingiz: {yosh} yosh")


# 4.os modulidan foydalanib, yangi papka yaratish.
import os

papka = "yangi_papka"

os.mkdir(papka)

print(f"'{papka}' nomli papka yaratildi.")


# 5.sys modulidan foydalanib, Python versiyasini chiqarish.
import sys

print("Python versiyasi:", sys.version)
