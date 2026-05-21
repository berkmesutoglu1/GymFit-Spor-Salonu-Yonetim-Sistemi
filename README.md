# 🏋️‍♂️ GymFit - Spor Salonu Yönetim Sistemi

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![Flask Version](https://img.shields.io/badge/flask-3.1.2-green.svg)](https://flask.palletsprojects.com/)
[![MySQL](https://img.shields.io/badge/mysql-XAMPP-orange.svg)](https://www.apachefriends.org/)
[![License](https://img.shields.io/badge/license-MIT-purple.svg)](LICENSE)

**GymFit**, spor salonu yöneticileri (adminler), eğitmenler (trainerlar) ve üyeler (müşteriler) arasındaki iletişimi, kayıtları, abonelikleri ve antrenman programlarını tek bir çatı altında toplayan modern, şık ve dinamik bir **Spor Salonu Yönetim Sistemi**dir. 

Modern web tasarım trendleri (Glassmorphic paneller, karanlık mod esintileri ve dinamik animasyonlar) göz önünde bulundurularak geliştirilen arayüzü sayesinde üst düzey bir kullanıcı deneyimi (UX) sunar.

---

## ✨ Öne Çıkan Özellikler

Sistem, **Rol Tabanlı Erişim Kontrolü (RBAC)** mimarisine sahiptir ve 3 farklı kullanıcı tipine özel paneller sunar:

### 👑 Yönetici (Admin) Paneli
Sistem yöneticilerinin salon genelindeki tüm finansal, idari ve üye verilerini tek bir ekrandan kontrol etmesini sağlar.
* **Detaylı Dashboard:** Toplam üye sayısı, aktif paket sayısı, anlık aktif abonelik sayısı, toplam kazanç grafikleri ve salon doluluk oranı göstergesi.
* **Üye Yönetimi:** Tüm üyelerin listelenmesi, detaylı inceleme, üye silme, yasaklama (ban) ve yasak kaldırma işlemleri.
* **Eğitmen Yönetimi:** Yeni eğitmen (trainer) hesapları oluşturma, listeleme ve eğitmen silme işlemleri.
* **Kategori ve Paket Yönetimi:** Üyelik paketlerinin kategorilerini (Fitness, Pilates, VIP vb.) yönetme; yeni paket ekleme, fiyat, süre ve kontenjan limitlerini güncelleme.
* **Excel Dışa Aktarım (Export):** Aktif abonelik listesini Excel (`.xlsx`) formatında dinamik ve otomatik sütun genişlikleriyle tek tıkla indirme.

### 💪 Eğitmen (Trainer) Paneli
Eğitmenlerin kendilerine atanan üyeleri takip etmesini ve onlara antrenman programı hazırlamasını kolaylaştırır.
* **Üye Gelişim Takibi:** Üyelerin kaydettiği fiziksel ölçüleri (kilo, göğüs, bel, kol) ve gelişim geçmişlerini detaylı inceleme.
* **Dinamik Antrenman Programı Hazırlama:** Seçilen üyeye özel program adı, süresi ve günleri (Gün 1, Gün 2 vb.) belirleyerek, hareket adı, set sayısı, tekrar ve notlar içeren dinamik antrenman programları atama.
* **Performans Takibi:** Üyelerin tamamladığı antrenman günlerinin anlık bildirimlerini alma.
* **Eğitmen Puanlama Sistemi:** Üyelerden gelen 5 yıldızlı değerlendirmelerin ortalamasını ve toplam oy sayısını görerek performansını takip etme.

### 👤 Üye (Müşteri) Paneli
Spor salonu üyelerinin kendi süreçlerini bağımsız olarak yönetmelerini sağlar.
* **Aktif Abonelik Takibi:** Satın alınan paketleri, başlangıç ve bitiş tarihlerini görüntüleme.
* **Abonelik İptal & İade:** Satın alınan paketi ilk 7 gün içerisinde iptal ederek ücret iade sürecini başlatma hakkı.
* **Abonelik Dondurma:** 6 ay ve üzeri uzun dönem paketleri 1 ay süreyle dondurabilme (bitiş tarihine +30 gün ekleme).
* **Kişisel Gelişim Kaydı:** Güncel kilo, göğüs, bel ve kol ölçülerini sisteme kaydederek gelişim grafiklerini (Chart.js destekli) görsel olarak takip etme.
* **Antrenman Programım:** Eğitmeni tarafından yazılan programdaki hareketleri, set ve tekrarları görerek tamamladığı antrenman günlerini işaretleme.
* **Eğitmenini Puanlama:** Kendisiyle ilgilenen eğitmene 1-5 arası puan vererek değerlendirme hakkı.
* **Şifre Sıfırlama Sistemi:** Şifresini unutan üyeler için e-posta doğrulamalı ve token süreli şifre sıfırlama mekanizması.

---

## 🛠️ Kullanılan Teknolojiler

* **Backend:** Python 3.8+, Flask Framework
* **Veritabanı Katmanı:** SQLAlchemy ORM, PyMySQL sürücüsü
* **Veritabanı Yönetimi:** MySQL (MariaDB / XAMPP)
* **Frontend:** HTML5, Vanilla CSS3 (Custom Glassmorphic UI), JavaScript (ES6+), Chart.js (Dinamik Grafikler için)
* **Veri Analitiği & Dışa Aktarım:** Pandas, OpenPyXL
* **Güvenlik & Doğrulama:** Werkzeug Security (Scrypt şifreleme), Flask-Login (Oturum Yönetimi)
* **İletişim Servisleri:** Flask-Mail (SMTP E-posta gönderimi), Itsdangerous (Güvenli Şifre Sıfırlama Tokenları)

---

## ⚙️ Kurulum ve Çalıştırma

Projeyi bilgisayarınızda yerel olarak çalıştırmak için lütfen aşağıdaki adımları sırasıyla uygulayınız:

### 1. Veritabanı Kurulumu (MySQL)
1. **XAMPP Control Panel** uygulamasını açın ve **Apache** ile **MySQL** modüllerini başlatın.
2. Web tarayıcınızdan **phpMyAdmin** (`http://localhost/phpmyadmin`) sayfasını açın.
3. `gym` adında yeni bir veritabanı oluşturun (Karakter kodlamasını `utf8mb4_turkish_ci` seçmeniz önerilir).
4. Oluşturduğunuz `gym` veritabanını seçip üst menüdeki **İçe Aktar (Import)** sekmesine gidin.
5. Proje klasöründeki `gym_veritabani.sql` dosyasını seçip sayfanın altındaki **İçe Aktar** butonuna tıklayarak verileri yükleyin.

### 2. Gerekli Kütüphanelerin Yüklenmesi
Terminal veya CMD ekranını proje dizininde açarak aşağıdaki komutla tüm bağımlılıkları yükleyin:
```bash
python -m pip install -r requirements.txt
```

### 3. Uygulamayı Başlatma
Terminalde aşağıdaki komutu çalıştırarak yerel sunucuyu ayağa kaldırın:
```bash
python app.py
```
Terminalde `Running on http://127.0.0.1:5000` çıktısını gördükten sonra tarayıcınızdan **[http://localhost:5000](http://localhost:5000)** adresine giderek siteyi kullanmaya başlayabilirsiniz!

---

## 🔑 Test Giriş Bilgileri

Sistemi farklı rollerle hemen test edebilmeniz için hazır tanımlanmış test hesapları:

| Rol | E-posta | Şifre | Giriş Sayfası |
| :--- | :--- | :--- | :--- |
| **Yönetici (Admin)** | `admin@gym.com` | `123456` | `/admin/login` *(Özel Yönetici Girişi)* |
| **Eğitmen (Trainer)** | `egitmen@gym.com` | `egitmen` | `/login` *(Genel Giriş)* |

> 💡 **Not:** Üye (müşteri) panelini test etmek için anasayfada yer alan **Kayıt Ol** bölümünden kendinize saniyeler içinde yeni bir test üyesi oluşturabilirsiniz.

---

## 📂 Proje Yapısı

```text
GymFit-Spor-Salonu-Yonetim-Sistemi/
│
├── instance/               # SQLite yerel veritabanı (İsteğe bağlı test için)
├── static/                 # CSS Tasarımları, Resimler ve Medya Dosyaları
│   ├── css/
│   │   └── style.css       # Özelleştirilmiş Glassmorphic Tasarım Sistemi
│   └── images/
├── templates/              # HTML Arayüz Şablonları (Jinja2)
│   ├── admin/              # Yöneticiye özel HTML sayfaları
│   ├── trainer/            # Eğitmene özel HTML sayfaları
│   ├── user/               # Üyeye özel HTML sayfaları
│   ├── auth/               # Giriş, Kayıt ve Şifre işlemleri HTML sayfaları
│   ├── corporate/          # Kurumsal sayfalar (Hakkımızda, SSS, Sözleşmeler)
│   └── base.html           # Ana Master Page şablonu
│
├── app.py                  # Uygulama ana giriş noktası ve tüm rotalar (Routes)
├── config.py               # Veritabanı ve Mail sunucusu SMTP ayarları
├── models.py               # Veritabanı tablolarının ORM modelleri
├── gym_veritabani.sql      # MySQL hazır veritabanı şeması ve örnek veriler
├── requirements.txt        # Projenin bağımlı olduğu Python kütüphaneleri
└── .gitignore              # Git versiyon kontrolünde dışarıda bırakılacaklar listesi
```

---
