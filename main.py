# # 13-m
# class Universitet:
#     def __init__(self, nomi, studentlar):
#         self.nomi = nomi
#         self.studentlar = studentlar
#
#     def qabul(self, n):
#         self.studentlar += n
#         print(f"{n} ta student qabul qilindi")
#
#     def bitiruv(self, n):
#         self.studentlar -= n
#         print(f"{n} ta student bitirdi")
#
#     def info(self):
#         print("Universitet:", self.nomi)
#         print("Studentlar soni:", self.studentlar)
#
#
# u = Universitet("TATU", 10000)
# u.qabul(500)
# u.bitiruv(300)
# u.info()

# # 14-m
# class Kafe:
#     def __init__(self, nomi, daromad):
#         self.nomi = nomi
#         self.daromad = daromad
#
#     def sotuv(self, summa):
#         self.daromad += summa
#         print(f"{summa} so‘m daromad qo‘shildi")
#
#     def harajat(self, summa):
#         self.daromad -= summa
#         print(f"{summa} so‘m harajat qilindi")
#
#     def info(self):
#         print("Kafe:", self.nomi)
#         print("Daromad:", self.daromad)
#
#
# k = Kafe("CoffeeTime", 100000)
# k.sotuv(50000)
# k.harajat(20000)
# k.info()

# # 15-m
# class Uy:
#     def __init__(self, manzil, narx):
#         self.manzil = manzil
#         self.narx = narx
#
#     def narx_oshir(self, qiymat):
#         self.narx += qiymat
#         print(f"Narx {qiymat} ga oshdi")
#
#     def narx_tushir(self, qiymat):
#         self.narx -= qiymat
#         print(f"Narx {qiymat} ga tushdi")
#
#     def info(self):
#         print("Manzil:", self.manzil)
#         print("Narx:", self.narx)
#
#
# u = Uy("Toshkent", 50000)
# u.narx_oshir(10000)
# u.narx_tushir(5000)
# u.info()
