import tkinter as tk
from tkinter import scrolledtext
import requests
import json

#AYARLAR
URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent"
API_ANAHTARI = "AIzaSyAVk9zYZZep9HdMYj_lZevdn8HpviEsmmk"

def ai_sorusunu_sor(event=None):
    metin = giris_kutusu.get("1.0", tk.END).strip()
    if not metin: return

    giris_kutusu.delete("1.0", tk.END)

    sonuc_ekrani.config(state=tk.NORMAL)
    
    sonuc_ekrani.insert(tk.END, f"\n👤 SEN: {metin}\n", "user_color")
    sonuc_ekrani.insert(tk.END, "[Sistem]: Düşünüyorum... ✨\n")
    sonuc_ekrani.update()
    sonuc_ekrani.see(tk.END)

    payload = {
        "contents": [{"parts": [{"text": f"{metin} (Lütfen Türkçe ve kısa cevapla)"}]}]
    }
    headers = {
        'Content-Type': 'application/json',
        'x-goog-api-key': API_ANAHTARI
    }

    try:
        response = requests.post(URL, headers=headers, data=json.dumps(payload))
        veriler = response.json()
        cevap = veriler['candidates'][0]['content']['parts'][0]['text']
        
        sonuc_ekrani.insert(tk.END, f"💡 ASİSTAN: {cevap}\n", "ai_color")
        sonuc_ekrani.insert(tk.END, "-"*40 + "\n")
    except Exception as e:
        sonuc_ekrani.insert(tk.END, f"[Hata]: Bir sorun oluştu!\n")
    
    sonuc_ekrani.config(state=tk.DISABLED)
    sonuc_ekrani.see(tk.END)
    return "break"

#ARAYÜZ
pencere = tk.Tk()
pencere.title("CODEBUDDY AI - Kod Asistanı")
pencere.geometry("500x650")
pencere.configure(bg="#2c3e50")

tk.Label(pencere, text="Sorunu Buraya Yaz", fg="black", bg="#ecf0f1", font=("Arial", 11, "bold")).pack(pady=10)

giris_kutusu = tk.Text(pencere, height=5, width=50, font=("Consolas", 11))
giris_kutusu.pack(pady=5)

#ENTER TUŞ BAĞLANTISI
pencere.bind('<Return>', ai_sorusunu_sor)

buton = tk.Button(pencere, text="Yapay Zekayı Konuştur 🚀", command=ai_sorusunu_sor, 
                  bg="#06755f", fg="white", font=("Arial", 11, "bold"), width=25, height=2)
buton.pack(pady=15)

sonuc_ekrani = scrolledtext.ScrolledText(pencere, height=18, width=55, state=tk.DISABLED, bg="#ecf0f1", font=("Arial", 10))
sonuc_ekrani.pack(pady=10, padx=10)

sonuc_ekrani.tag_config("user_color", foreground="#7DB4EC", font=("Arial", 10, "bold"))
sonuc_ekrani.tag_config("ai_color", foreground="#2c3e50")

pencere.mainloop()