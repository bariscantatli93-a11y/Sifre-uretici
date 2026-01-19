import random
import string
import subprocess
from datetime import datetime

# Basit parola (sen değiştir, daha güçlü yap)
DOGRU_PAROLA = "bariscan123"

print("🔐 Güçlü Şifre Üreticici - Barışcan Edition 🚀")
parola = input("Lütfen parolayı gir (dosyayı korumak için): ")
if parola != DOGRU_PAROLA:
    print("Yanlış parola! Güvenlik için çıkılıyor. 👋")
    exit()

print("Parola doğru! Devam ediyoruz...")

def generate_password(length=12, include_symbols=True):
    characters = string.ascii_letters + string.digits
    if include_symbols:
        characters += string.punctuation
    
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

try:
    uzunluk = int(input("Şifre uzunluğu kaç karakter olsun? (Örn: 16, min 8): "))
    if uzunluk < 8:
        print("En az 8 karakter olsun, güvenlik için! Tekrar dene.")
        exit()
except ValueError:
    print("Sayı gir lütfen kral!")
    exit()

sembol_sec = input("Semboller (!@#$ vb.) olsun mu? (e/h): ").lower()
include_symbols = sembol_sec == 'e'

yeni_sifre = generate_password(uzunluk, include_symbols)
print("\n💥 İşte senin ultra güçlü şifren:")
print(yeni_sifre)

# Otomatik clipboard'a kopyala
try:
    subprocess.run(['termux-clipboard-set'], input=yeni_sifre, text=True, check=True)
    print("\n📋 Şifre otomatik kopyalandı! Direkt yapıştırabilirsin.")
except Exception:
    print("\nClipboard otomatik kopyalanamadı. Elle kopyala.")

# Şifreyi dosyaya kaydet
dosya_adi = "sifrelerim.txt"
tarih = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
kayit = f"[{tarih}] Uzunluk: {uzunluk} | Sembol: {'Evet' if include_symbols else 'Hayır'} | Şifre: {yeni_sifre}\n"

with open(dosya_adi, "a") as dosya:
    dosya.write(kayit)

print(f"\n📁 Şifre '{dosya_adi}' dosyasına kaydedildi!")
print("Dosyayı görmek için: cat sifrelerim.txt")
print("Bir daha ister misin? Komutu tekrar çalıştır: python sifre.py")
