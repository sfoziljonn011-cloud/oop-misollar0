# ism = "Ali"
# yoshi = 40
# mutaxassisligi = "bolalar shifokori"

# print(f"shifokorning ismi {ism}\n shifokorning yoshi {yoshi}\n shifokorning mutahassisligi:{mutaxassisligi}")

# ism2 = "Mirzobek"
# yoshi2 = 23
# mutahassisligi2 = "dasturlash sohasida ishlaydi"

# print(f" oquvchining ismi {ism2}\n oquvchining yoshi{yoshi2}\n oquvchining mutahassisligi:{mutahassisligi2}")

# opject orientd programming(oop)
# calss va opject

# class Shifokor: #bu shablon
#     def __init__(self, ism, yoshi, mutaxassisligi):
#         self.ism = ism
#         self.yoshi = yoshi
#         self.mutaxassisligi = mutaxassisligi

#     def malumot_ber(self):
#         return f"shifokorning ismi {self.ism}\n shifokorning yoshi {self.yoshi}\n shifokorning mutahassisligi:{self.mutaxassisligi}"
    
# shifokor1 = Shifokor("Ali", 40, "bolalar shifokori")   
# print(shifokor1.malumot_ber())

# 1

# class student:
#     def __init__(self, ism, yosh, ballari):
#         self.ism = ism
#         self.yosh = yosh
#         self.ballari = ballari
#     def malumot_ber(self):
#         return f"oquvchining ismi {self.ism}\n oquvchining yoshi{self.yosh}\n oquvchining ballari:{self.ballari}"   
# student1 = student("Foziljon", 15, 5)
# print(student1.malumot_ber())

# 2
# class Avto:
#     def __init__(self, yil, mashina_model, rang):
#         self.year = yil
#         self.model = mashina_model
#         self.color = rang

#     def get_info(self):
#         return f"madeli: {self.model}\n yili: {self.year}\n rangi: {self.color}"
# car1 = Avto (2024 "Toyota Camry", "qora")
# print(car1.get_info())
# 3


# 4
# class Dokon:
#     def __init__(self, non, gosht, ichimlik ):
#         self.non1 = non
#         self.gosht2 = gosht
#         self.ichimlik3= ichimlik
#     def royhatni_chiqar(self):
#         return f"mahsulot1: {self.non1} \n mahsulot2: {self.gosht2} \n mahsulot3:{self.ichimlik3} " 
# dokon1 = Dokon ("non", "gosht", "ichimlik")
# print(dokon1.royhatni_chiqar())
          

# 5
# class Kompaniya:
#     def __init__(self, nom):
#         self.nom = nom
#         self.ishchilar = []

#     def ishchi_qoshish(self, ism):
#         self.ishchilar.append(ism)

#     def barcha_ishchilar(self):
#         for ishchi in self.ishchilar:
#             print(ishchi)


# k1 = Kompaniya("TechSoft")
# k1.ishchi_qoshish("Ali")
# k1.ishchi_qoshish("Vali")
# k1.barcha_ishchilar()

# 6
# class Mashina:
#     def __init__(self, model, tezlik=0):
#         self.model = model
#         self.tezlik = tezlik

#     def tezlik_oshir(self, miqdor):
#         self.tezlik += miqdor

#     def tezlik_kamaytir(self, miqdor):
#         self.tezlik -= miqdor
#         if self.tezlik < 0:
#             self.tezlik = 0


# m1 = Mashina("BMW", 50)
# m1.tezlik_oshir(20)
# m1.tezlik_kamaytir(30)
# print(m1.tezlik)

# 7
# class Telefon:
#     def __init__(self, nom, brend, batareya=0):
#         self.nom = nom
#         self.brend = brend
#         self.batareya = batareya

#     def zaryadlash(self, miqdor):
#         self.batareya += miqdor
#         if self.batareya > 100:
#             self.batareya = 100


# t1 = Telefon("Galaxy S23", "Samsung", 50)
# t1.zaryadlash(30)
# print(t1.batareya)

# 8
# class Oqituvchi:
#     def __init__(self, ism, fan, tajriba):
#         self.ism = ism
#         self.fan = fan
#         self.tajriba = tajriba

#     def info(self):
#         print(f"Ism: {self.ism}, Fan: {self.fan}, Tajriba: {self.tajriba} yil")


# o1 = Oqituvchi("Dilnoza", "Matematika", 10)
# o1.info()

# 9
# class Kompyuter:
#     def __init__(self, ram, hdd, cpu):
#         self.ram = ram
#         self.hdd = hdd
#         self.cpu = cpu

#     def info(self):
#         print(f"RAM: {self.ram}GB, HDD: {self.hdd}GB, CPU: {self.cpu}")


# k1 = Kompyuter(16, 512, "Intel i7")
# k1.info()

# 10
# class Kitob:
#     def __init__(self, nom, muallif, sahifa_soni):
#         self.nom = nom
#         self.muallif = muallif
#         self.sahifa_soni = sahifa_soni

#     def info(self):
#         print(f"Nom: {self.nom}, Muallif: {self.muallif}, Sahifa soni: {self.sahifa_soni}")

# k1 = Kitob("Alchemist", "Paulo Coelho", 200)
# k1.info()

# 11
# class Shaxs:
#     def __init__(self, ism, yosh):
#         self.ism = ism
#         self.yosh = yosh

#     def tanishuv(self):
#         print(f"Salom, mening ismim {self.ism}, yoshim {self.yosh} da.")


# sh1 = Shaxs("Aziz", 20)
# sh1.tanishuv()

# 12
# class Maktab:
#     def __init__(self, nom):
#         self.nom = nom
#         self.sinflar = []

#     def sinf_qoshish(self, sinf):
#         self.sinflar.append(sinf)


# m1 = Maktab("45-maktab")
# m1.sinf_qoshish("9-A")
# print(m1.sinflar)

# 13
# class Kitob:
#     def __init__(self, nom, muallif, sahifa):
#         self.nom = nom
#         self.muallif = muallif
#         self.sahifa = sahifa

#     def info(self):
#         print(f"Nom: {self.nom}, Muallif: {self.muallif}, Sahifa: {self.sahifa}")

# k1 = Kitob("O'tkan kunlar", "Abdulla Qodiriy", 300)
# k1.info()

# 14. Kutubxona class yarating. Unda Kitob class obyektlarini saqlang va kitob qo‘shish metodini yozing.

# class Kutubxona:
#     def __init__(self, nom):
#         self.nom = nom
#         self.kitoblar = []

#     def kitob_qoshish(self, kitob):
#         self.kitoblar.append(kitob)
    
# k1 = Kutubxona("Shaxr kutubxonasi")
# k1.kitob_qoshish("O'tkan kunlar")  
# print(k1.kitoblar)


# 15. Do‘kon va Mahsulot classlarini bog‘lang. Do‘konda mahsulot obyektlari saqlansin.

# class Mahsulot:
#     def __init__(self, nom, narx):
#         self.nom = nom
#         self.narx = narx

#     def info(self):
#         return f"Mahsulot nomi: {self.nom}, Narxi: {self.narx} so'm"
# mahsulot1 = Mahsulot("Olma", 5000)
# print(mahsulot1.info())

# 16
# class Hayvon:
#     def __init__(self, ism, turi):
#         self.ism = ism
#         self.turi = turi

#     def ovoz_chiqar(self):
#         return f"{self.ism} ({self.turi}) ovoz chiqarmoqda!"
# h1 = Hayvon ("Mushuk", "Pishiq")
# print(h1.ovoz_chiqar())    

# 17

# class Uy:
#     def __init__(self, manzil, xona_soni):         self.manzil = manzil
#         self.xona_soni = xona_soni
#     def info(self):
#         return f"Manzil: {self.manzil}, Xona soni: {self.xona_soni}"
    
# u1 = Uy ("Toshkent, Chilonzor", 3)
# print(u1.info())

# 18
# class Shaxs:
#     def __init__(self, ism, yosh):
#         self.ism = ism
#         self.yosh = yosh


# class Oila:
#     def __init__(self, familiya):
#         self.familiya = familiya
#         self.azolar = []

#     def azo_qoshish(self, shaxs):
#         if isinstance(shaxs, Shaxs):
#             self.azolar.append(shaxs)

#     def barcha_azolar(self):
#         for azo in self.azolar:
#             return f"{azo.ism} - {azo.yosh} yosh"
# sh1 = Shaxs("Ali", 40)
# sh2 = Shaxs("Vali", 35) 
# o1 = Oila("Aliyevlar")
# o1.azo_qoshish(sh1)
# o1.azo_qoshish(sh2)
# print(o1.barcha_azolar())

# 19
# class Sportchi:
#     def __init__(self, ism, sport_turi, natija):
#         self.ism = ism
#         self.sport_turi = sport_turi
#         self.natija = natija

#     def info(self):
#         return f"{self.ism} | Sport: {self.sport_turi} | Natija: {self.natija}"
    
# s1 = Sportchi("Usain Bolt", "Yugurish", "9.58 sekund")
# print(s1.info())

# 20. Stadion class yarating. Unda Sportchi obyektlarini saqlang.
#      def __init__(self, obyekt):
#           self.

# stadion_nomi  = "Paxtakor"
# sport_turlari = "Fudbol,Yugurish"
# ish_vaqti = "9:00 dan 19:00 gacha"
# sportchi1 = "Masharipov"
# print(f"{stadion_nomi} stadionidagi sport turlari : {sport_turlari} va ish vaqti : {ish_vaqti}\nSportchi : {sportchi1}")
# stadion_nomi2  = "Bunyodkor"
# sport_turlari2 = "Fudbol,Yugurish,Sakrash"
# ish_vaqti2 = "9:00 dan 20:00 gacha"
# sportchi2 = "Shomurodov"
# print(f"{stadion_nomi2} stadionidagi sport turlari : {sport_turlari2} va ish vaqti : {ish_vaqti2}\nSportchi : {sportchi2}")

# class Stadion:
#     def __init__(self,nomi,sport_turi,ish_vaqti):
#         self.name  = nomi
#         self.sport_turi = sport_turi
#         self.time = ish_vaqti
    
#     def add_sportchi(self, spotchi_ismi):
#         return f"{self.name} stadionida {self.sport_turi} sport turlari va ish vaqti : {self.time} mavjud va sportchilar : {spotchi_ismi}"
        


        
# station1 = Stadion("Paxtakor","Fudbol,Yugurish,Sakrash", "9:00 dan 19:00 gacha")

# print(station1.add_sportchi("Masharipov"))
# print(station1.add_sportchi("Shomurodov"))


# 21. Kompaniya va Ishchi classlarini bog‘lang. Ishchilar Kompaniyaga qo‘shilsin.

# class Kompaniya:
#     def __init__(self,nomi, ish_turi, Ish_vaqti):
#         self.nomi=nomi
#         self.ishturi=ish_turi
#         self.vaqti=Ish_vaqti

#     def add_ishchilar(self, ishchi_nomi):
#         return f"{self.nomi} kanpaniyada {self.ishturi} ish turi va ish vaqti : {self.vaqti} mavjud va ishchilar : {ishchi_nomi}"

# Kompaniya1 = Kompaniya ("IT", "yordamchi", "10:00 dan 20:00 gacha")

# print(Kompaniya1.add_ishchilar("Sadullayev Foziljon"))

# 22. Kino class yarating. Unda nom, janr va davomiylik atributlari bo‘lsin.

# class Kino:
#     def __init__(self, nom, janr, davomiylik):
#         self.nom = nom
#         self.janr = janr
#         self.davomiylik = davomiylik
#     def info(self):
#         return f"Kino nomi: {self.nom}\nJanr: {self.janr}\nDavomiylik: {self.davomiylik} minut"
# kino1 = Kino("Titanik", "Drama, Romantik", 195)
# print(kino1.info())

# 23. KinoTeatr class yarating. Unda Kino obyektlarini saqlang.
 
# class Kinoteatr:
#     def __init__(self, kino, boshlanish_vaqti):
#         self.kino=kino
#         self.boshlanishvaqti=boshlanish_vaqti

#     def add_kinolar (self, kinolar_nomi):
#         return f"{self.kino} Kinoteatrda kino vaqti {self.boshlanishvaqti} "

# Kinoteatr1= Kinoteatr("Titanik", "13:00 dan  15:00 gacha")

# print(Kinoteatr1.add_kinolar("Titanik"))


# 24. Maktab classida O‘qituvchi class obyektlari saqlansin

# class maktab:
#     def __init__(self, nomi, manzili, boshlanish_vaqti):
#         self.nomi = nomi
#         self.manzili = manzili
#         self.boshlanish_vaqti = boshlanish_vaqti
#         self.oqituvchilar = []

#     def add_oqituvchi(self, oqituvchi_nomi):
#         self.oqituvchilar(oqituvchi_nomi)
#         return f"{self.nomi} maktabida {self.boshlanish_vaqti} gacha boladi mavjud  oqituvchilar : {', '.join(self.oqituvchilar)}"
# maktab1 = maktab("8-maktab", "xorazm, pitnak", "8:30 dan 13:00 gacha")
# print(maktab1.add_oqituvchi("Dilnoza"))
# print(maktab1.add_oqituvchi("Azizbek"))

# 25. Universitet classida Fakultet class obyektlarini saqlang.

# class Fakultet:
#     def __init__(self, nomi, yonalishi):
#         self.nomi = nomi
#         self.yonalishi = yonalishi
#         self.talabalar = []
    
#     def add_talaba(self, talaba_nomi):
#         self.talabalar(talaba_nomi)
#         return f"{self.nomi} fakultetida {self.yonalishi} yonalishi mavjud va talabalar : {', '.join(self.talabalar)}"
    
# Fakultet1 = Fakultet("Informatika", "Dasturlash")
# print(Fakultet1.add_talaba("Foziljon"))
# print(Fakultet1.add_talaba("Azizbek"))

# 26. Avtosalon class yarating. Unda Avto obyektlari saqlansin.

# class Avto:
#     def __init__(self, model, yil, rang):
#         self.model = model
#         self.yil = yil
#         self.rang = rang
#         self.avotomabillar = []

#     def add_avto(self, avto_nomi):
#         self.avotomabillar(avto_nomi)
#         return f"{self.model} avtosalonida {self.yil} yil va {self.rang} rangdagi avtomobillar mavjud : {', '.join(self.avotomabillar)}"
# avto1 = Avto("Toyota Camry", 2024, "qora")
# print(avto1.add_avto("Toyota Camry"))

# 27. Kasalxona class yarating. Unda Shifokor obyektlari saqlansin.

# class Shifokor:
#     def __init__(self, ism, mutaxassisligi):
#         self.ism = ism
#         self.mutaxassisligi = mutaxassisligi
#         self.kasalxonalar = []

#     def add_kasalxona(self, kasalxona_nomi):
#         self.kasalxonalar(kasalxona_nomi)
#         return f"{self.ism} shifokorining mutaxassisligi {self.mutaxassisligi} va kasalxonalar : {', '.join(self.kasalxonalar)}"
# shifokor1 = Shifokor("Ali", "bolalar shifokori")
# print(shifokor1.add_kasalxona("xorazm shaxari"))
# print(shifokor1.add_kasalxona("pitnak shifoxonasi"))

# 28. O‘yinchi class yarating. Unda ism, level, ball atributlari bo‘lsin

# class Oyinchi:
#     def __init__(self, ism, level, ball):
#         self.ism = ism
#         self.level = level
#         self.ball = ball

#     def info(self):
#         return f"O'yinchi: {self.ism}, Level: {self.level}, Ball: {self.ball}"
# oyinchi1 = Oyinchi("Foziljon", 5, 98)
# print(oyinchi1.info())

# 29. O‘yin class yarating. Unda O‘yinchi obyektlarini saqlang

# class Oyin:
#     def __init__(self, nomi):
#         self.nomi = nomi
#         self.oyinchilar = []

#     def add_oyinchi(self, oyinchi_nomi):
#         self.oyinchilar.append(oyinchi_nomi)
#         return f"{self.nomi} o'yinida mavjud o'yinchilar : {', '.join(self.oyinchilar)}"
# oyin1 = Oyin("Futbol")
# print(oyin1.add_oyinchi("Ronaldo"))
# print(oyin1.add_oyinchi("Neymar"))
# 30. Restoran class yarating. Unda taomlar ro‘yxati bo‘lsin.

# class Restoran:
#     def __init__(self, nomi):
#         self.nomi = nomi
#         self.taomlar = []

#     def add_taom(self, taom_nomi):
#         self.taomlar(taom_nomi)
#         return f"{self.nomi} restoranida mavjud taomlar : {', '.join(self.taomlar)}"
# restoran1 = Restoran("foziljon restorani")
# print(restoran1.add_taom("palov"))
# print(restoran1.add_taom("shashlik"))
# print(restoran1.add_taom("manti"))
# print(restoran1.add_taom("somsa"))
# print(restoran1.add_taom("lag'mon"))

# 31. Taom class yarating. Unda nom, narx, kaloriya atributlari bo‘lsin.


# class Taom:
#     def __init__(self, nom, narx , kaloriya):
#         self.taomnomi = nom
#         self.narxi = narx
#         self.kaloriya = kaloriya
#         self.taomlar = []
    
#     def info(self):
#         return f"Taom nomi:{self.taomnomi}\nTaom narxi:{self.narxi}\nKaloriyasi:{self.kaloriya}"
# taom1 = Taom("Shashlik" , "15000 so'm" , 250)
# print(taom1.info())

# 32. Restoran classida Taom obyektlarini saqlang va menyuni chiqaruvchi metod yozing.

# class Restoran:
#     def __init__(self, nomi, narxi,):
#         self.taomnomi = nomi
#         self.narx = narxi
#         self.menyu = []

#     def info(self):
#         return f"taomlar nomi: {self.taomnomi}\ntaom narxi: {self.narx}"
# Restoran1 = Restoran("lagmon", "narxi: 25000")
# print(Restoran1.info())

# 33. Kompyuter classida dasturlar ro‘yxatini saqlang. Yangi dastur qo‘shish metodini yozing.

# class Kampyuter:
#     def __init__(self, dasturlar):
#         self.dastur = dasturlar
#         self.Dasturlar = []
#     def add_dastur(self, dastur_nomi):
#         self.Dasturlar.append(dastur_nomi)
#         return f"Dastur qo'shildi: {dastur_nomi}"
# kompyuter1 = Kampyuter("Microsoft Word")
# print(kompyuter1.add_dastur("Microsoft Excel"))



# 34. Dastur class yarating. Unda nom, versiya va ishlab chiquvchi atributlari bo‘lsin.

# class Dastur:
#     def __init__(self, nom, versiya, ishlab_chiquvchi):
#         self.nom = nom
#         self.versiya = versiya    
#         self.ishlab_chiquvchi = ishlab_chiquvchi
#     def info(self):
#         return f"Dastur nomi: {self.nom}\nVersiya: {self.versiya}\nIshlab chiquvchi: {self.ishlab_chiquvchi}"
# dastur1 = Dastur("Microsoft Word", "16.0", "Microsoft Corporation")
# print(dastur1.info())

# 35. Bank class yarating. Unda mijozlar ro‘yxatini saqlang.

# class Bank:
#     def __init__(self, nomi):
#         self.nomi = nomi
#         self.mijozlar = []

#     def add_mijoz(self, mijoz_ismi):
#         self.mijozlar.append(mijoz_ismi)
#         return f"Mijoz qo'shildi: {mijoz_ismi}"
# bank1 = Bank("Xorazm bank")
# print(bank1.add_mijoz("foziljon"))

# 36. Mijoz class yarating. Unda ism va balans atributlari bo‘lsin.

# class Mijoz:  
#     def __init__(self, ism, balans):
#         self.ism = ism
#         self.balans = balans
#     def info(self):
#         return f"Mijoz ismi: {self.ism}\nBalans: {self.balans} so'm"
# mijoz1 = Mijoz("Foziljon", 100000)
# Mijoz("Foziljon", 100000)
# print(mijoz1.info())

# 37. Sinf classida fanlar ro‘yxatini saqlang. Yangi fan qo‘shuvchi metod yozing.

# class Sinf:
#     def __init__(self, nomi):
#         self.nomi = nomi
#         self.fanlar = []
#     def add_fan(self, fan_nomi):
#         self.fanlar.append(fan_nomi)
#         return f"Fan qo'shildi: {fan_nomi}"
# sinf1 = Sinf("8-A")
# print(sinf1.add_fan("Matematika"))
# print(sinf1.add_fan("Fizika"))
# print(sinf1.add_fan("Informatika"))

# 38. Fan class yarating. Unda nom va o‘qituvchi atributlari bo‘lsin.

# class Fan:
#     def __init__(self, nom, oqituvchi):
#         self.nomi = nom
#         self.oqituvchi = oqituvchi
#     def info(self):
#         return f"Fan nomi: {self.nomi}\nO'qituvchi: {self.oqituvchi}"
# fan1 = Fan("informatika", "ruslan")
# print(fan1.info())

# 39. Universitet classida talabalar va o‘qituvchilar ro‘yxatini alohida saqlang.


# 40. Market class yarating. Unda mijozlar va mahsulotlar ro‘yxati bo‘lsin.

# class Market :
#     def __init__(self, market_nomi, ):
#         self.marketname = market_nomi
#         self.mijozlar = []   
#         self.mahsulotlar = []
#     def add_clent (self , mijoz_id , mijoz_name , mijoz_hisob):
#         info = f"mijoz id: {mijoz_id} , mijoz name: {mijoz_name} , mijoz hisob: {mijoz_hisob}"
#         self.mijozlar.append(info)
#         return f"mijoz qo'shildi: {info}"
#     def add_product (self , mahsulot_id , mahsulot_name , mahsulot_narx):
#         info = f"mahsulot id: {mahsulot_id} , mahsulot name: {mahsulot_name} , mahsulot narx: {mahsulot_narx}"
#         self.mahsulotlar.append(info)
#         return f"mahsulot qo'shildi: {info}"
# market1 = Market("foziljon market")
# print(market1.add_clent(1, "Foziljon", 100000))
# print(market1.add_clent(2, "Azizbek", 150000))
# print(market1.add_product(1, "Olma", 5000))


# 41. Teatr class yarating. Unda spektakllar ro‘yxati bo‘lsin.

# class Teatr:
#     def __init__(self, teatr_nomi):
#         self.teatr_nomi=teatr_nomi
#         self.spektakl = []
#     def add_spektakl(self, spektakl_nomi):
#         self.spektakl.append(spektakl_nomi)
#         return f"Spektakl qo'shildi: {spektakl_nomi}"
# teatr1 = Teatr("Gafur G'ulom nomidagi teatr")
# print(teatr1.add_spektakl("Alpomish"))

# 42. Spektakl class yarating. Unda nom, muallif va vaqt atributlari bo‘lsin.

# class Spektakl:
#     def __init__(self, nom, muallif, vaqt):
#         self.nom = nom
#         self.muallif = muallif
#         self.vaqt = vaqt
#     def info(self):
#         return f"Spektakl nomi: {self.nom}\nMuallif: {self.muallif}\nVaqt: {self.vaqt}"
# spektakl1 = Spektakl("Alpomish", "G'afur G'ulom", "2 soat")
# print(spektakl1.info())


# 43. Qishloq class yarating. Unda Uy obyektlari saqlansin.

# class Uy:
#     def __init__(self, manzil, xona_soni):
#         self.manzil = manzil
#         self.xona_soni = xona_soni

#     def info(self):
#         return f"Manzil: {self.manzil}, Xona soni: {self.xona_soni}"
# uy1 = Uy("Toshkent, Chilonzor", 3)
# print(uy1.info())



# 44. Bankomat class yarating. Unda BankHisob obyektlari bilan ishlovchi metod yozing.
# class Bankomat:
#     def __init__(self, nomi):
#         self.nomi = nomi
#         self.bankhisoblar = []

#     def add_bankhisob(self, bankhisob_nomi):
#         self.bankhisoblar.append(bankhisob_nomi)
#         return f"BankHisob qo'shildi: {bankhisob_nomi}"
# bankomat1 = Bankomat("Xorazm bankomat")
# print(bankomat1.add_bankhisob("Foziljon"))

# 45. Kitob do‘koni class yarating. Unda Kitob obyektlari saqlansin.

# class Kitob_dokoni:
#     def __init__(self, nomi):
#         self.nomi = nomi
#         self.kitoblar = []

#     def add_kitob(self, kitob_nomi):
#         self.kitoblar.append(kitob_nomi)
#         return f"Kitob qo'shildi: {kitob_nomi}"
# kitob_dokoni1 = Kitob_dokoni("Shaxr kitob dokoni")
# print(kitob_dokoni1.add_kitob("O'tkan kunlar"))
# print(kitob_dokoni1.add_kitob("Uchar gilam"))

# 46. Talaba classida fanlarga baho qo‘shuvchi metod yozing.

# class Talaba:
#     def __init__(self, ism, yosh):
#         self.ism = ism
#         self.yosh = yosh
#         self.fanlar = {}

#     def baho_qoshish(self, fan_nomi, baho):
#         self.fanlar[fan_nomi] = baho
#         return f"{self.ism} talabasiga {fan_nomi} faniga {baho} ball qo'shildi."
# talaba1 = Talaba("Foziljon", 15)
# print(talaba1.baho_qoshish("Matematika", 15))


# 47. Kutubxona classida kitoblarni izlash metodini yozing.

# class Kutubxona:
#     def __init__(self, nomi):
#         self.nomi = nomi
#         self.kitoblar = []

#     def kitob_qoshish(self, kitob_nomi):
#         self.kitoblar.append(kitob_nomi)
#         return f"Kitob qo'shildi: {kitob_nomi}"

#     def kitob_izlash(self, kitob_nomi):
#         if kitob_nomi in self.kitoblar:
#             return f"{kitob_nomi} kitobi kutubxonada mavjud."
#         else:
#             return f"{kitob_nomi} kitobi kutubxonada mavjud emas."
# kutubxona1 = Kutubxona("Shaxr kutubxonasi")
# print(kutubxona1.kitob_qoshish("O'tkan kunlar"))

# 48. Maktab classida o‘qituvchilar va sinflarni bog‘lovchi metod yozing.

# class Maktab:
#     def __init__(self, nomi):
#         self.nomi = nomi
#         self.oqituvchilar = []
#         self.sinflar = []

#     def boglash(self, oqituvchi_nomi, sinf_nomi):
#         self.oqituvchilar.append(oqituvchi_nomi)
#         self.sinflar.append(sinf_nomi)
#         return f"{self.nomi} maktabida {oqituvchi_nomi} o'qituvchi {sinf_nomi} sinfini o'qitadi."
# maktab1 = Maktab("8-maktab")
# print(maktab1.boglash("Dilnoza", "8-A"))




# 49. Firma class yarating. Unda shartnomalar ro‘yxatini saqlang.

# class Firma:
#     def __init__(self, nomi):
#         self.nomi = nomi
#         self.shartnomalar = []

#     def add_shartnoma(self, shartnoma_nomi):
#         self.shartnomalar.append(shartnoma_nomi)
#         return f"Shartnoma qo'shildi: {shartnoma_nomi}"
# firma1 = Firma("TechSoft")
# print(firma1.add_shartnoma("Loyiha A"))



# 50. Loyiha class yarating. Unda ishtirokchilar obyektlari saqlansin va loyiha haqida info() metodini yozing.

# class Loyiha:
#     def __init__(self, nomi):
#         self.nomi = nomi
#         self.ishtirokchilar = []

#     def add_ishtirokchi(self, ishtirokchi_nomi):
#         self.ishtirokchilar.append(ishtirokchi_nomi)
#         return f"Istirokchi qo'shildi: {ishtirokchi_nomi}"

#     def info(self):
#         return f"Loyiha nomi: {self.nomi}\nIstirokchilar: {', '.join(self.ishtirokchilar)}"
# loyiha1 = Loyiha("Loyiha A")
# print(loyiha1.add_ishtirokchi("Foziljon"))






