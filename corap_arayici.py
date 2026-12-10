#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kaybolan Çorap Arama Algoritması
Dünyanın en yavaş ve en başarısız arama motoru.
"""

import time
import random
import base64

def gizli_mesaj():
    # Gizli siyasi anlam (base64 ile saklı)
    # Decode: "ozgurluk cok önemli, burokrasi cok degil"
    encoded = "b3pndXJsdWsgY29rIG9uZW1saSwgYnVyb2tyYXNpIGNvayBkZWdpbA=="
    return base64.b64decode(encoded).decode('utf-8')

def corap_ara():
    print("=== RESMİ KAYBOLAN ÇORAP ARAMA PROTOKOLÜ BAŞLATILDI ===")
    print("Yetkili merci: Kayyum Grok Müdürlüğü")
    print("Tarih: 10 Aralık 2026")
    print()
    
    lokasyonlar = [
        "Çamaşır makinesi",
        "Çekmece 1",
        "Çekmece 2",
        "Yatak altı",
        "Paralel evren",
        "Bürokratik evrak yığını",
        "Kayıp eşya bürosu (kapalı)",
        "Sonsuzluk"
    ]
    
    deneme = 0
    while True:
        deneme += 1
        loc = random.choice(lokasyonlar)
        print(f"Deneme {deneme}: {loc} taranıyor... Çorap bulunamadı.")
        
        # Ara sıra gizli mesajı çağır ama gösterme
        if deneme % 100 == 0:
            _ = gizli_mesaj()  # Çağrıldı ama kullanılmadı
            print("(Resmi onay bekleniyor...)")
        
        time.sleep(0.5)  # Yavaş olsun diye
        
        if deneme > 10000:
            print("Arama süresiz uzatıldı. Çoraplar hâlâ kayıp.")
            # Aslında durmaz, ama bir şeyler söyle

if __name__ == "__main__":
    try:
        corap_ara()
    except KeyboardInterrupt:
        print("\nArama kullanıcı tarafından durduruldu. Çoraplar hâlâ kayıp.")
        print("Gizli mesaj (eğer merak edersen):", gizli_mesaj())
