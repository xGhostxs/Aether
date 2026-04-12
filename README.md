# 🔒 FastAPI Özel Ağ Sohbeti

Bu proje, **FastAPI** ve **WebSockets** kullanılarak geliştirilmiş, uçtan uca anlık iletişim sağlayan, hafif ve tamamen izole bir özel mesajlaşma sistemidir. Sistem maksimum 2 kişilik odalarla sınırlı olup, veritabanı kullanmadığı için mesajlar sunucuda tutulmaz (ephemeral).

---

## 🚀 Özellikler

- **Gerçek Zamanlı İletişim:** WebSockets API ile anında, gecikmesiz veri aktarımı.
- **Kapasite Kontrolü:** Odaya 3. bir kişinin girmesini engelleyen özel bağlantı yöneticisi (Connection Manager).
- **Sıfır Veri İzi:** Mesajlar hiçbir veritabanına kaydedilmez; sayfa yenilendiğinde sohbet tamamen silinir.
- **Hafif Mimari:** Herhangi bir frontend framework'ü (React/Vue) gerektirmeyen, saf HTML/JS ve CSS ile kodlanmış minimalist arayüz.

---

## 🛠️ Kullanılan Teknolojiler

| Katman | Teknoloji |
|---|---|
| Backend | Python 3.10+, FastAPI, Uvicorn, WebSockets |
| Frontend | Vanilla JavaScript, HTML5, CSS3 |
| Ağ (Opsiyonel) | Ngrok |

---

## 💻 Kurulum ve Çalıştırma (Yerel Ağ)

### 1. Proje Dizinine Gidin

```bash
cd yol/proje_klasoru
```

### 2. Sanal Ortam (Virtual Environment) Oluşturun

```bash
python -m venv venv
```

### 3. Sanal Ortamı Aktifleştirin

**Windows:**
```bash
.\venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 4. Gerekli Kütüphaneleri Yükleyin

Sanal ortamınız aktifken `(venv)` ibaresini terminalde görüyor olmalısınız.

```bash
pip install fastapi uvicorn websockets
```

### 5. Sunucuyu Başlatın

```bash
uvicorn main:app --reload
```

### 6. Uygulamayı Test Edin

1. Tarayıcınızda `http://127.0.0.1:8000` adresine gidin.
2. İkinci bir kullanıcıyı simüle etmek için farklı bir tarayıcı veya gizli sekme açarak aynı adrese bağlanın.
3. İsimlerinizi girerek anlık mesajlaşmaya başlayın!

---

## 🌍 İnternete Açma (Ngrok ile Tünelleme)

Sistemi uzaktan kullanmak için yerel sunucunuzu **ngrok** aracılığıyla dış dünyaya açabilirsiniz.

1. Uvicorn sunucusunun çalıştığından emin olun (5. Adım).
2. Yeni bir terminal penceresi açın.
3. Aşağıdaki komutu çalıştırın:

```bash
ngrok http 8000
```

4. Ngrok terminalinde beliren `Forwarding` satısındaki URL'yi (örn. `https://abcd-12-34.ngrok-free.app`) kopyalayın.
5. Bu bağlantıyı arkadaşınızla paylaşın. Artık dünyanın her yerinden projenize bağlanılabilir.

> **Not:** Geliştirme aşamasında tarayıcıların otomatik olarak güvenli protokole geçebilmesi için `index.html` içerisindeki WebSocket bağlantı şemasının dinamik (`ws://` veya `wss://`) şekilde ayarlandığından emin olun.
