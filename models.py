from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class Kullanici(db.Model, UserMixin):
    # Sistemdeki tüm kullanıcıları (Admin, Eğitmen, Üye) temsil eden ana model.
    # Rol tabanlı erişim (role-based access) kontrolü 'rol' alanı üzerinden yapılır.
    __tablename__ = 'kullanici'
    id = db.Column(db.Integer, primary_key=True)
    ad_soyad = db.Column(db.String(100), nullable=False)
    eposta = db.Column(db.String(120), unique=True, nullable=False)
    sifre_hash = db.Column(db.String(256), nullable=False)
    rol = db.Column(db.String(20), default='user') # 'admin', 'trainer' veya 'user' olabilir
    olusturulma_tarihi = db.Column(db.DateTime, default=datetime.utcnow)
    yasakli_mi = db.Column(db.Boolean, default=False)
    yasak_nedeni = db.Column(db.String(255), nullable=True)
    
    # Kullanıcının satın aldığı paketlerin ilişkisi (Bire-Çok)
    abonelikler = db.relationship('Abonelik', backref='kullanici', lazy=True)

class Kategori(db.Model):
    # Spor salonu paketlerinin gruplandırıldığı kategori modeli (Örn: Vücut Geliştirme, Pilates).
    __tablename__ = 'kategori'
    id = db.Column(db.Integer, primary_key=True)
    ad = db.Column(db.String(50), nullable=False)
    aciklama = db.Column(db.Text, nullable=True)
    
    paketler = db.relationship('Paket', backref='kategori', lazy=True)

class Paket(db.Model):
    # Sistemde satılan üyelik paketlerini temsil eden model.
    # Her paket bir kategoriye bağlıdır ve fiyat/süre bilgilerini içerir.
    __tablename__ = 'paket'
    id = db.Column(db.Integer, primary_key=True)
    kategori_id = db.Column(db.Integer, db.ForeignKey('kategori.id'), nullable=False)
    ad = db.Column(db.String(100), nullable=False)
    sure_ay = db.Column(db.Integer, nullable=False)
    fiyat = db.Column(db.Float, nullable=False)
    aciklama = db.Column(db.Text, nullable=True)
    kontenjan_limiti = db.Column(db.Integer, nullable=False)
    
    abonelikler = db.relationship('Abonelik', backref='paket', lazy=True)

class Abonelik(db.Model):
    # Kullanıcı ile Paket arasındaki satın alma/abonelik ilişkisini tutan model.
    # Aboneliğin bitiş tarihi ve aktiflik durumu buradan takip edilir.
    __tablename__ = 'abonelik'
    id = db.Column(db.Integer, primary_key=True)
    kullanici_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), nullable=False)
    paket_id = db.Column(db.Integer, db.ForeignKey('paket.id'), nullable=False)
    baslangic_tarihi = db.Column(db.DateTime, default=datetime.utcnow)
    bitis_tarihi = db.Column(db.DateTime, nullable=False)
    aktif_mi = db.Column(db.Boolean, default=True)
    odeme_tarihi = db.Column(db.DateTime, default=datetime.utcnow)

class AntrenmanProgrami(db.Model):
    # Eğitmenler tarafından müşterilere (üyelere) özel hazırlanan antrenman programı modeli.
    # İçerisinde birden fazla 'AntrenmanGunu' barındırır.
    __tablename__ = 'antrenman_programi'
    id = db.Column(db.Integer, primary_key=True)
    ad = db.Column(db.String(100), nullable=False)
    sure_hafta = db.Column(db.Integer, nullable=False)
    egitmen_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), nullable=False)
    musteri_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), nullable=False)
    olusturulma_tarihi = db.Column(db.DateTime, default=datetime.utcnow)
    
    # İlişkiler: Programı yazan eğitmen ve programı alan müşteri
    egitmen = db.relationship('Kullanici', foreign_keys=[egitmen_id], backref='verilen_programlar')
    musteri = db.relationship('Kullanici', foreign_keys=[musteri_id], backref='alinan_programlar')
    
    # Program silindiğinde ona bağlı günlerin de silinmesi için cascade kullanıyoruz
    gunler = db.relationship('AntrenmanGunu', backref='program', lazy=True, cascade="all, delete-orphan")

class AntrenmanGunu(db.Model):
    # Bir antrenman programının belirli bir gününü (Örn: 1. Gün - Göğüs) temsil eder.
    # İçerisinde o gün yapılacak 'Egzersiz' listesini tutar.
    __tablename__ = 'antrenman_gunu'
    id = db.Column(db.Integer, primary_key=True)
    program_id = db.Column(db.Integer, db.ForeignKey('antrenman_programi.id'), nullable=False)
    gun_adi = db.Column(db.String(50), nullable=False)
    egzersizler = db.relationship('Egzersiz', backref='gun', lazy=True, cascade="all, delete-orphan")

class Egzersiz(db.Model):
    # Antrenman gününün içine eklenen spesifik hareketleri (Örn: Bench Press, 3 set, 10 tekrar) tutar.
    __tablename__ = 'egzersiz'
    id = db.Column(db.Integer, primary_key=True)
    gun_id = db.Column(db.Integer, db.ForeignKey('antrenman_gunu.id'), nullable=False)
    ad = db.Column(db.String(100), nullable=False)
    set_sayisi = db.Column(db.Integer, nullable=False)
    tekrar = db.Column(db.String(50), nullable=False)
    agirlik = db.Column(db.String(50), nullable=True)
    notlar = db.Column(db.Text, nullable=True)

class GelisimKaydi(db.Model):
    # Üyelerin fiziksel gelişimlerini (kilo, ölçü vb.) tarih bazlı kaydettikleri model.
    # Dashboard üzerindeki gelişim grafikleri bu verilerden beslenir.
    __tablename__ = 'gelisim_kaydi'
    id = db.Column(db.Integer, primary_key=True)
    kullanici_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), nullable=False)
    tarih = db.Column(db.DateTime, default=datetime.utcnow)
    kilo = db.Column(db.Float, nullable=True)
    gogus = db.Column(db.Float, nullable=True)
    bel = db.Column(db.Float, nullable=True)
    kol = db.Column(db.Float, nullable=True)
    
    kullanici = db.relationship('Kullanici', backref='gelisim_kayitlari', lazy=True)

class AntrenmanGecmisi(db.Model):
    # Üyelerin kendilerine atanan antrenman günlerini tamamlayıp tamamlamadığını takip eden model.
    # Üye antrenmanı bitirdiğinde bu tabloya bir log düşülür.
    __tablename__ = 'antrenman_gecmisi'
    id = db.Column(db.Integer, primary_key=True)
    kullanici_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), nullable=False)
    gun_id = db.Column(db.Integer, db.ForeignKey('antrenman_gunu.id'), nullable=False)
    tarih = db.Column(db.DateTime, default=datetime.utcnow)
    tamamlandi_mi = db.Column(db.Boolean, default=True)
    
    kullanici = db.relationship('Kullanici', backref='antrenman_gecmisleri', lazy=True)
    gun = db.relationship('AntrenmanGunu', backref='tamamlanma_gecmisleri', lazy=True)

class Bildirim(db.Model):
    # Sistem içi duyuru ve uyarıları yöneten model.
    # Örn: Yeni antrenman programı atandığında üyeye giden bildirimler.
    __tablename__ = 'bildirim'
    id = db.Column(db.Integer, primary_key=True)
    alici_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), nullable=False)
    mesaj = db.Column(db.String(255), nullable=False)
    okundu_mu = db.Column(db.Boolean, default=False)
    tarih = db.Column(db.DateTime, default=datetime.utcnow)
    
    alici = db.relationship('Kullanici', backref='bildirimler', lazy=True)
