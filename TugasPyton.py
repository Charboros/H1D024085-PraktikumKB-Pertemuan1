import random # import library random untuk memilih buah secara acak
import datetime as dt # import library datetime untuk menampilkan tanggal dan waktu saat ini

# print tanggal dan waktu saat ini
print(dt.datetime.now(),"\n")

list = ["apel", "jeruk", "mangga", "pisang", "semangka"] # list buah
list_acak = random.choice(list) # memilih buah secara acak dari list

# print pertanyaan kepada pengguna
print(f'''Owi ingin membeli buah dipasar, dan dia ingin sebanyak 5 jenis buah, 
yaitu {list[0]}, {list[1]}, {list[2]}, {list[3]}, dan {list[4]}.
Namun, ketika Owi sampai di rumah,
dia menyadari bahwa dia lupa membeli satu jenis buah yang sangat dia sukai. 
Buah yang dia sukai adalah ?\n''')

# input jawaban dari pengguna
jawaban = input("Jawaban: ")

# mengecek apakah jawaban sesuai dengan buah yang dipilih secara acak oleh variabel list_acak
if jawaban==list_acak:
    print("Selamat, jawaban kamu benar!")
else:    
    print(f"Maaf, jawaban kamu salah. Buah yang benar adalah {list_acak}.")