#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Çay Molası Yönetim Sistemi
Dünyanın en gereksiz ama en ciddi kodu.
"""

import random
import time

def cay_demle(saniye=180):
    print(f"🍵 Çay demleniyor... {saniye} saniye bekleniyor (çok ciddi).")
    for i in range(5):
        print(".", end="", flush=True)
        time.sleep(0.5)
    print("\n✅ Çay hazır! Mola başlasın.")
    return "Demlendi"

def saka_puanla():
    puan = random.randint(1, 10)
    if puan == 10:
        return "Mükemmel şaka. Hiç gülünmedi."
    return f"Şaka puanı: {puan}/10. Daha iyisini yap."

def quantum_seker():
    seker = random.choice(["1 küp", "2 küp", "0 küp (quantum süperpozisyon)"])
    return f"Önerilen şeker: {seker}"

def main():
    print("=" * 50)
    print("ABARTILI ÇAY MOLASI YÖNETİM SİSTEMİ v1.0")
    print("=" * 50)
    
    cay_demle()
    print(saka_puanla())
    print(quantum_seker())
    
    # Gizli not: bazen sistemler değişir, ama çay kalır.
    gizli = "c2l5YXNpIGJpciBzaWV5"  # base64
    print(f"\nSistem durumu: Normal (gizli kod: {gizli[:5]}...)")
    print("\n🎯 Mola tamamlandı. İşe dön. Ya da dönme.")

if __name__ == "__main__":
    main()
