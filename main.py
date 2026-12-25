import random

def oyunu_baslat():
    print("=== Sayı Tahmin Oyununa Hoş Geldiniz! ===")
    print("1 ile 100 arasında bir sayı tuttum. Bakalım kaç denemede bulacaksın?")

    hedef_sayi = random.randint(1, 100)
    tahmin_sayisi = 0

    while True:
        try:
            tahmin = int(input("\nTahmininiz: "))
            tahmin_sayisi += 1

            if tahmin < 1 or tahmin > 100:
                print("Lütfen 1 ile 100 arasında bir sayı girin.")
            elif tahmin < hedef_sayi:
                print("Daha büyük bir sayı dene!")
            elif tahmin > hedef_sayi:
                print("Daha küçük bir sayı dene!")
            else:
                print(f"\nTebrikler! {hedef_sayi} sayısını {tahmin_sayisi} denemede buldun.")
                break
        except ValueError:
            print("Geçersiz giriş! Lütfen sadece tam sayı girin.")

if __name__ == "__main__":
    oyunu_baslat()
