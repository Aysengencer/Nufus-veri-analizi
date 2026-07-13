import contextvars  
import sys
import matplotlib.pyplot as plt

dosya = open("nufus.txt","r")
with open("nufus.txt","r+") as dosya:  
    data = dosya.read()
    kelime = data.split(",")


kadin_nufus = []
erkek_nufus = []
cocuk_nufus = []
iller = []

try:
    with open ("nufus.txt","r",encoding="utf-8") as data:
      for satir in data:
        kelime = satir.split(",")
        kelimeler = [eleman.replace("\n", "") for eleman in kelime]
     
        iller.append(kelimeler[0])
        kadin_nufus.append(kelimeler[1])
        erkek_nufus.append(kelimeler[2])
        cocuk_nufus.append(kelimeler[3])
        

except:
    print("bir hata oluştu!")
finally:
    data.close() 

iller.pop(0)
kadin_nufus.pop(0)
erkek_nufus.pop(0)
cocuk_nufus.pop(0)

yeni_kadin_nufus = list(map(int, kadin_nufus))
yeni_erkek_nufus = list(map(int, erkek_nufus))
yeni_cocuk_nufus = list(map(int, cocuk_nufus))

print(iller)


while (True):
    secim = input("Görmek istediğiniz toplam nüfusu seçiniz(kadin/erkek/cocuk):")
    print("bu kısmı atlamak ister misiniz? (e/h)")
    atla = input()
    if (atla == "e"):
       print("total kadin nüfusu = 23332500")
       print("total erkek nüfusu = 23148101")
       print("total cocuk nüfusu = 19136242")
       print("total birey nüfusu = 65616843")
       break
       
    elif (secim == "kadin"):
      toplam_kadin_nufus = sum(x for x in yeni_kadin_nufus)
      print(toplam_kadin_nufus)
    elif (secim == "erkek"):
       toplam_erkek_nufus = sum(x for x in yeni_erkek_nufus)
       print(toplam_erkek_nufus)
    elif (secim == "cocuk"):
       toplam_cocuk_nufus = sum(x for x in yeni_cocuk_nufus)
       print(toplam_cocuk_nufus)
    else:
       print("hatalı seçim.")


    

total_kadin = "23332500"
total_erkek = "23148101"
total_cocuk = "19136242"
total_birey = "65616843"

kadin = int(total_kadin)
erkek = int(total_erkek)
cocuk = int(total_cocuk)
birey = int(total_birey)


print("---Nüfus Ortalama Hesaplama---")

kadin_ortalama = int(total_kadin)/int(total_birey)
print(f"Kadın nüfusunun toplam nüfusa oranı:{kadin_ortalama}")
erkek_ortalama = int(total_erkek)/int(total_birey)
print(f"Erkek nüfusunun toplam nüfusa oranı:{erkek_ortalama}")
cocuk_ortalama = int(total_cocuk)/int(total_birey)
print(f"Çocuk nüfusunun toplam nüfusa oranı:{cocuk_ortalama}")


while (True):
   devam = input("Devam etmek istiyor musunuz?(e/h)")
   if (devam == "e"):
      print("Grafik sorgulamaya aktarılıyor...")
      break
   else:
      print("Nüfus sorgulama programı kapatılıyor...")
      sys.exit()


print("----Nüfus Verilerinin Grafikleri----")
while 1:
   print("1:Pasta Dilimi Nüfus Grafiği")
   print("2:Bar Nüfus Grafiği")
   print("3:Point Nüfus Grafiği")
   answer = (input("Hangi grafik türünü görmek istiyorsunuz?"))
   log_out = (input("Çıkış yapmak istiyor musunuz?(e/h)"))
   
   if (log_out == "e"):
      print("Çıkış yapılıyor...")
      sys.exit()
   elif (answer == "1"):
      sizes = [17.78, 17.64, 14.58, 50.00]
      plt.pie(sizes, labels=['Kadın Nüfusu', 'Erkek Nüfusu', 'Çocuk Nüfusu', 'Toplam Birey Nüfusu'], autopct='%1.1f%%')
      plt.title('Percentage-labeled Pie Chart')
      plt.show()

   elif (answer == "2"):
      library = ['Kadınlar', 'Erkekler', 'Çocucklar', 'Toplam Birey']
      chosen_by = [17.78, 17.64, 14.58, 50.00]
      plt.bar(library, chosen_by, color='skyblue')
      plt.xlabel('Nüfuslar')
      plt.ylabel('Nüfus Sayısı')
      plt.title('Bar Nüfus Grafiği')
      plt.show()

   elif (answer == "3"):
       x = [0,"Kadin","Erkek","Çocuk","Toplam Birey"]
       y = [0,17.78,17.64,14.58,50.00]
 
       plt.plot(x, y, color='green', linestyle='dashed', linewidth = 3,
       marker='o', markerfacecolor='blue', markersize=12)
       plt.ylim(0,60)
       plt.xlim(0,5)
       plt.xlabel('Nüfuslar')
       plt.ylabel('Nüfus Oranları')
       plt.title('Point Nüfus Grafiği')
       plt.show()
       

   else:
      print("Yanlış seçim yaptınız. Tekrar deneyiniz.")
      






























