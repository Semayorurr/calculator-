print("|------------------------------------|\n" 
      "|           |7||8||9|  +             |\n"
      "|           |4||5||6|  -             |\n"
      "|           |1||2||3|  x             |\n"
      "|              |0|     /             |\n"
      "|------------------------------------|\n"
      "|                                    |\n"
      "|------------------------------------|\n")
harf=input("Hangi işlemi yapmak istiyorsunuz? :(+,x,/,-)")
if harf=='+':
 sayi=int(input("ilk sayıyı girin: "))
 sayi2=int(input("ikinci sayıyı girin: "))
 sonuc=sayi+sayi2
 print(f'{sayi} + {sayi2} = {sonuc} ')
if harf=='-':
 sayi=int(input("ilk sayıyı girin: "))
 sayi2=int(input("ikinci sayıyı girin: "))
 if sayi>=sayi2:
  sonuc=sayi-sayi2
  print(f'{sayi} - {sayi2} = {sonuc}')
 else:
  sonuc=sayi2-sayi
  print(f'{sayi2} - {sayi} = {sonuc}')
if harf=='x':
  sayi=int(input("ilk sayıyı girin: "))
  sayi2=int(input("ikinci sayıyı girin: "))
  sonuc=sayi*sayi2
  print(f'{sayi} x {sayi2} = {sonuc}')
if harf=='/':
 sayi=float(input("ilk sayıyı girin: "))
 sayi2=float(input("ikinci sayıyı girin: "))
 sonuc=sayi/sayi2
 print(f'{sayi} / {sayi2} = {sonuc}')
cevap=input("devam etmek istiyor musunuz? :(e/E,h/H)")
while True:
 if cevap=='e' or cevap=='E':
  harf=input("Hangi işlemi yapmak istiyorsunuz? :(+,x,/,-)")
  if harf=='+':
   sayi=int(input("ilk sayıyı girin: "))
   sayi2=int(input("ikinci sayıyı girin: "))
   sonuc=sayi+sayi2
   print(f'{sayi} + {sayi2} = {sonuc} ')
  if harf=='-':
   sayi=int(input("ilk sayıyı girin: "))
   sayi2=int(input("ikinci sayıyı girin: "))
   if sayi>=sayi2:
    sonuc=sayi-sayi2
    print(f'{sayi} - {sayi2} = {sonuc}')
   else:
    sonuc=sayi2-sayi
    print(f'{sayi2} - {sayi} = {sonuc}')
  if harf=='x':
   sayi=int(input("ilk sayıyı girin: "))
   sayi2=int(input("ikinci sayıyı girin: "))
   sonuc=sayi*sayi2
   print(f'{sayi} x {sayi2} = {sonuc}')
  if harf=='/':
   sayi=float(input("ilk sayıyı girin: "))
   sayi2=float(input("ikinci sayıyı girin: "))
   sonuc=sayi/sayi2
   print(f'{sayi} / {sayi2} = {sonuc}')
  cevap=input("devam etmek istiyor musunuz? :(e/E,h/H)")
 else:
  break