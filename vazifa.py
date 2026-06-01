import os
os.system("cls")

# 1.m

# class Talaba:
#     def __init__(self,n,a):
#         self.name = n
#         self.age = a
#     def __str__(self):
#         return f"{self.name} ({self.age} yosh)"
    

# class Kurs:
#     def __init__(self,k_n,k_t):
#         self.kurs_name = k_n
#         self.kurs_teacher = k_t
#         self.talabalar_soni = 0
#         self.talabalar = []

#     def add(self,new_student):
#         self.talabalar.append(new_student)
#         self.talabalar_soni +=1

#     def delete(self,student):
#         if student in self.talabalar:
#             self.talabalar.remove(student)
#             self.talabalar_soni -= 1

#     def info_kurs(self):
#         print(f"\nKurs: {self.kurs_name}")
#         print(f"O'qituvchi: {self.kurs_teacher}")
#         print(f"Talabalar soni: {self.talabalar_soni}")

#         for talaba in self.talabalar:
#             print("-", talaba)

# kurs1 = Kurs("Python","Ali")
# kurs2 = Kurs("Java","Vali")

# for i in range(1,11):
#     kurs1.add(Talaba(f"Talaba{i}",18+i))
# for i in range(11,21):
#     kurs2.add(Talaba(f"Talaba{i}",18+i))
    
# # kurs1.delete(kurs1.talabalar[0])
# # kurs2.delete(kurs2.talabalar[0])

# kurs1.info_kurs()
# kurs2.info_kurs()


# 2.m

# class Convertor:
#     def ru_to_en(self, text):
#         return text.encode("cp1251").decode("utf-8", errors="ignore")

#     def en_to_ru(self, text):
#         return text.encode("utf-8").decode("cp1251", errors="ignore")

# c = Convertor()

# matn1 = "Salom dunyo"
# natija1 = c.en_to_ru(matn1)
# print("en_to_ru:", natija1)

# natija2 = c.ru_to_en(natija1)
# print("ru_to_en:", natija2)
        

# 3.m

# class String:
#     def __init__(self, text):
#         self.text = text

#     def to_lower(self):
#         result = ""
#         for i in self.text:
#             if 'A' <= i <= 'Z':
#                 result += chr(ord(i) + 32)
#             else:
#                 result += i
#         return result

#     def to_upper(self):
#         result = ""
#         for i in self.text:
#             if 'a' <= i <= 'z':
#                 result += chr(ord(i) - 32)
#             else:
#                 result += i
#         return result

#     def is_lower(self):
#         for i in self.text:
#             if 'A' <= i <= 'Z':
#                 return False
#         return True

#     def is_upper(self):
#         for i in self.text:
#             if 'a' <= i <= 'z':
#                 return False
#         return True


# s = String("Salom")

# print(s.to_lower()) 
# print(s.to_upper())  
# print(s.is_lower()) 
# print(s.is_upper()) 
    
        
# 4.m

# class Taqvim:
    
#     def hijriyga(self, yil):
#         return int((yil - 622) * 33 / 32)

#     def grigoriyanga(self, yil):
#         return int(yil * 32 / 33 + 622)

#     def kabisami(self, yil):
#         if (yil % 400 == 0) or (yil % 4 == 0 and yil % 100 != 0):
#             return True
#         return False


# t = Taqvim()

# print(t.hijriyga(2025))     
# print(t.grigoriyanga(1447)) 
# print(t.kabisami(2024))     
# print(t.kabisami(2025))      