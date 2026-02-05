"""Harcama Takip Uygulamasi Betik Dilleri Final Proje Odevi"""

from datetime import datetime
class HarcamaTakip:

    """Harcama takip sistemi icin ana sinif. Harcamalari tutar ve yonetir."""

    def __init__(self):
        """Harcama listesini baslatir."""

        self.harcamalar = []
    def harcamalari_ekle(self):
        """Yeni bir harcama ekler. Kullanicidan aciklama, tutar ve tarih bilgisi alir."""

        print("\n~Harcama Ekle~")
        """Aciklama kontrolu"""
        while True:
            try:
                aciklama = input("Aciklama: ").strip()
                if not aciklama:
                    print("Hata: Aciklama bos olamaz!")
                    continue
                break
            except Exception as e:
                print(f"Hata olustu: {e}")
        """Tutar kontrolu"""
        while True:
            try:
                tutar_str = input("Tutar: ")
                tutar = float(tutar_str)
                if tutar <= 0:
                    print("Hata: Tutar pozitif bir sayi olmalidir!")
                    continue
                break
            except ValueError:
                print("Hata: Gecerli bir sayi giriniz!")
            except Exception as e:
                print(f"Hata olustu: {e}")
        """Tarih kontrolu"""
        while True:
            try:
                bugunun_tarihi = datetime.now().strftime("%d.%m.%Y")
                tarih_girisi = input(f"Tarih (gg.aa.yyyy) [Enter = {bugunun_tarihi}]: ").strip()

                if not tarih_girisi:
                    tarih = bugunun_tarihi
                else:
                    datetime.strptime(tarih_girisi, "%d.%m.%Y")
                    tarih = tarih_girisi
                break
            except ValueError:
                print("Hata: Gecersiz tarih formati! (gg.aa.yyyy)")
            except Exception as e:
                print(f"Hata olustu: {e}")
        """Harcamayi listeye ekle"""
        harcama = {
            'aciklama': aciklama,
            'tutar': tutar,
            'tarih': tarih
        }
        self.harcamalar.append(harcama)
        print("Harcama basariyla eklendi!")
    def harcamalari_listele(self):
        """Tum harcamalari tutara gore buyukten kucuge siralayarak listeler."""

        print("\n~Harcama Listesi~")
        if not self.harcamalar:
            print("Henuz kayitli harcama bulunmamaktadir.")
            return

        """Tutara gore buyukten kucuge sirala"""
        sirali_harcamalar = sorted(self.harcamalar, key=lambda x: x['tutar'], reverse=True)
        for i, harcama in enumerate(sirali_harcamalar, 1):
            print(f"\n{i}. Harcama:")
            print(f"   Tarih: {harcama['tarih']}")
            print(f"   Aciklama: {harcama['aciklama']}")
            print(f"   Tutar: {harcama['tutar']:.2f} TL")
    def toplami_hesapla(self):
        """Toplam harcama tutarini hesaplar ve ekrana yazdirir."""

        print("\n~Toplam Harcama~")
        if not self.harcamalar:
            print("Henuz kayitli harcama bulunmamaktadir.")
            return
        toplam = sum(harcama['tutar'] for harcama in self.harcamalar)
        print(f"Toplam Harcama: {toplam:.2f} TL")
def menuyu_goster():
    """Ana menuyu ekrana yazdirir."""


    print("~HARCAMA TAKIP SISTEMI~")
    print("1- Harcama Ekle")
    print("2- Harcamalari Listele")
    print("3- Toplam Harcamayi Goster")
    print("0- Cikis")
def main():
    """Programin ana fonksiyonu. Menu dongusunu yonetir."""

    sistem = HarcamaTakip()
    print("\nHarcama Takip Uygulamasina Hosgeldiniz!")
    while True:
        try:
            menuyu_goster()
            secim = input("\nIstediginiz secenegi seciniz: ").strip()

            if secim == '1':
                sistem.harcamalari_ekle()
            elif secim == '2':
                sistem.harcamalari_listele()
            elif secim == '3':
                sistem.toplami_hesapla()
            elif secim == '0':
                print("\nProgram sonlandiriliyor... Gule gule!")
                break
            else:
                print("Hata: Gecersiz secenek! Lutfen 0-3 arasi bir deger giriniz.")
        except KeyboardInterrupt:
            print("\n\nProgram kullanici tarafindan sonlandirildi.")
            break
        except Exception as e:
            print(f"Beklenmeyen bir hata olustu: {e}")
            print("Program devam ediyor...")
"""Programi baslat"""
main()