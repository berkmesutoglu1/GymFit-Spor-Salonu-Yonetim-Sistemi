from flask import Flask, render_template, redirect, url_for, request, flash, session, jsonify
import subprocess
import os
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
from config import Config
from models import db, Kullanici, Kategori, Paket, Abonelik, AntrenmanProgrami, AntrenmanGunu, Egzersiz, GelisimKaydi, AntrenmanGecmisi, Bildirim
from flask_mail import Mail, Message
from itsdangerous import URLSafeTimedSerializer

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
mail = Mail(app)
s = URLSafeTimedSerializer(app.config['SECRET_KEY'])

login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.login_message = 'Lütfen bu sayfayı görüntülemek için giriş yapın.'
login_manager.login_message_category = 'warning'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return Kullanici.query.get(int(user_id))

# --- Otomatik Veritabanı Yedekleme Sistemi ---
@app.after_request
def auto_backup(response):
    # Eğer bir form gönderildiyse (POST) ve işlem başarılıysa veritabanını yedekle
    if request.method == 'POST' and response.status_code < 400:
        try:
            # XAMPP varsayılan yolu
            mysqldump_path = r'C:\xampp\mysql\bin\mysqldump.exe'
            output_path = os.path.join(app.root_path, 'gym_veritabani.sql')
            # Arka planda sessizce yedek al
            subprocess.Popen(f'"{mysqldump_path}" -u root gym > "{output_path}"', shell=True)
        except:
            pass
    return response

# --- Örnek Veri Ekleyici (Sadece geliştirme aşaması için) ---
@app.cli.command("init-db")
def init_db():
    with app.app_context():
        db.create_all()
        # Admin oluştur
        if not Kullanici.query.filter_by(eposta='admin@gym.com').first():
            admin = Kullanici(
                ad_soyad='Sistem Yöneticisi',
                eposta='admin@gym.com',
                sifre_hash=generate_password_hash('123456'),
                rol='admin'
            )
            db.session.add(admin)
            db.session.commit()
        print("Veritabanı oluşturuldu ve admin (admin@gym.com/123456) eklendi.")

# ==========================================
# GİRİŞ VE ANA SAYFA (PUBLIC ROUTES)
# ==========================================

@app.route('/')
def index():
    # Sistemin ana sayfası (Landing Page).
    # Veritabanındaki kategoriler ve paketler çekilerek anasayfada sergilenir.
    kategoriler = Kategori.query.all()
    paketler = Paket.query.all()
    return render_template('index.html', kategoriler=kategoriler, paketler=paketler)

@app.route('/hakkimizda')
def about():
    return render_template('corporate/about.html')

@app.route('/sss')
def faq():
    return render_template('corporate/faq.html')

@app.route('/kullanici-sozlesmesi')
def terms():
    return render_template('corporate/terms.html')

@app.route('/gizlilik-politikasi')
def privacy():
    return render_template('corporate/privacy.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    # Üye giriş işlemleri. Formdan alınan e-posta ve şifre veritabanıyla kıyaslanır.
    # Başarılı girişte rol tabanlı yönlendirme yapılır.
    if current_user.is_authenticated:
        if current_user.rol == 'admin':
            return redirect(url_for('admin_dashboard'))
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        eposta = request.form.get('eposta')
        sifre = request.form.get('sifre')
        
        user = Kullanici.query.filter_by(eposta=eposta).first()
        if user and check_password_hash(user.sifre_hash, sifre):
            if user.yasakli_mi:
                flash(f'Hesabınız yasaklanmıştır! Neden: {user.yasak_nedeni}', 'danger')
                return redirect(url_for('login'))
                
            if user.rol == 'admin':
                flash('Yöneticiler buradan giriş yapamaz. Lütfen yönetici girişini kullanın.', 'danger')
                return redirect(url_for('login'))
            login_user(user)
            flash('Giriş başarılı!', 'success')
            next_page = request.args.get('next')
            return redirect(next_page or url_for('dashboard'))
        else:
            flash('E-posta veya şifre hatalı.', 'danger')
            
    return render_template('auth/login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    # Sisteme yeni üye kayıt olma işlemi. 
    # Aynı e-posta ile kayıt engellenir ve güçlü şifre kuralları denetlenir.
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        ad_soyad = request.form.get('ad_soyad')
        eposta = request.form.get('eposta')
        sifre = request.form.get('sifre')
        
        # E-posta kontrolü
        if Kullanici.query.filter_by(eposta=eposta).first():
            flash('Bu e-posta adresi zaten kullanımda.', 'warning')
            return redirect(url_for('register'))
            
        # Şifre kuralları kontrolü
        import re
        if len(sifre) < 8 or not re.search(r"[A-Z]", sifre) or not re.search(r"\d", sifre) or not re.search(r"[!@#$%^&*(),.?\":{}|<>]", sifre):
            flash('Şifreniz en az 8 karakter, 1 büyük harf, 1 sayı ve 1 sembol (!@#$ vb.) içermelidir.', 'danger')
            return redirect(url_for('register'))
            
        yeni_kullanici = Kullanici(
            ad_soyad=ad_soyad,
            eposta=eposta,
            sifre_hash=generate_password_hash(sifre),
            rol='user'
        )
        db.session.add(yeni_kullanici)
        db.session.commit()
        
        flash('Kayıt başarılı! Lütfen giriş yapın.', 'success')
        return redirect(url_for('login'))
        
    return render_template('auth/register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.context_processor
def inject_notifications():
    if current_user.is_authenticated:
        unread_notifications = Bildirim.query.filter_by(alici_id=current_user.id, okundu_mu=False).order_by(Bildirim.tarih.desc()).all()
        return dict(unread_notifications=unread_notifications)
    return dict(unread_notifications=[])

@app.route('/read-notification/<int:notif_id>')
@login_required
def read_notification(notif_id):
    notif = Bildirim.query.get_or_404(notif_id)
    if notif.alici_id == current_user.id:
        notif.okundu_mu = True
        db.session.commit()
    return redirect(request.referrer or url_for('dashboard'))

# --- USER ROUTES ---

@app.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        eposta = request.form.get('eposta')
        user = Kullanici.query.filter_by(eposta=eposta).first()
        if user:
            token = s.dumps(user.eposta, salt='sifre-sifirlama')
            link = url_for('reset_password', token=token, _external=True)
            msg = Message('Şifre Sıfırlama Talebi - GymFit', recipients=[user.eposta])
            msg.html = f"""
            <div style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #0b132b; color: #ffffff; padding: 40px; border-radius: 15px; max-width: 600px; margin: 20px auto; border: 1px solid #1e293b;">
                <div style="text-align: center; margin-bottom: 30px;">
                    <h1 style="color: #3b82f6; margin: 0; font-size: 32px; letter-spacing: 2px;">GYMFIT</h1>
                    <div style="height: 2px; width: 50px; background: #3b82f6; margin: 10px auto;"></div>
                </div>
                
                <h2 style="color: #ffffff; font-size: 20px; margin-bottom: 20px;">Merhaba {user.ad_soyad},</h2>
                
                <p style="line-height: 1.6; color: #d1d5db; font-size: 16px;">
                    Hesabınız için bir şifre sıfırlama talebi aldık. Şifrenizi yenilemek ve antrenmanlarınıza kaldığınız yerden devam etmek için aşağıdaki butona tıklayabilirsiniz:
                </p>
                
                <div style="text-align: center; margin: 40px 0;">
                    <a href="{link}" style="background-color: #3b82f6; color: #ffffff; padding: 16px 32px; text-decoration: none; border-radius: 8px; font-weight: bold; font-size: 16px; box-shadow: 0 4px 15px rgba(59, 130, 246, 0.4); display: inline-block;">Şifremi Sıfırla</a>
                </div>
                
                <p style="font-size: 0.9rem; color: #94a3b8; line-height: 1.5; background: rgba(255,255,255,0.05); padding: 15px; border-radius: 5px; border-left: 3px solid #3b82f6;">
                    <strong>Not:</strong> Bu bağlantı güvenlik nedeniyle 30 dakika boyunca geçerlidir. <br>
                    Eğer bu talebi siz yapmadıysanız, bu e-postayı güvenle silebilirsiniz.
                </p>
                
                <div style="margin-top: 40px; padding-top: 20px; border-top: 1px solid #1e293b; text-align: center;">
                    <p style="font-size: 12px; color: #64748b; margin: 0;">Bu otomatik bir e-postadır, lütfen yanıtlamayınız.</p>
                    <p style="font-size: 12px; color: #64748b; margin-top: 5px;">© 2026 GymFit Management System</p>
                </div>
            </div>
            """
            try:
                mail.send(msg)
                flash(f'Şifre sıfırlama bağlantısı {eposta} adresine gönderildi. Lütfen e-postanızı kontrol edin.', 'success')
            except Exception as e:
                print(e)
                flash('E-posta gönderilirken bir hata oluştu. Lütfen config.py dosyasındaki mail (SMTP) ayarlarını kontrol edin.', 'danger')
        else:
            flash('Bu e-posta adresi sistemde bulunamadı.', 'danger')
        return redirect(url_for('login'))
    return render_template('auth/forgot_password.html')

@app.route('/reset-password/<token>', methods=['GET', 'POST'])
def reset_password(token):
    try:
        eposta = s.loads(token, salt='sifre-sifirlama', max_age=1800) # 30 dakika
    except Exception:
        flash('Şifre sıfırlama bağlantısı geçersiz veya süresi dolmuş.', 'danger')
        return redirect(url_for('forgot_password'))

    if request.method == 'POST':
        sifre = request.form.get('sifre')
        sifre_tekrar = request.form.get('sifre_tekrar')
        
        if sifre != sifre_tekrar:
            flash('Şifreler birbiriyle eşleşmiyor.', 'danger')
            return redirect(url_for('reset_password', token=token))
            
        import re
        if len(sifre) < 8 or not re.search(r"[A-Z]", sifre) or not re.search(r"\d", sifre) or not re.search(r"[!@#$%^&*(),.?\":{}|<>]", sifre):
            flash('Şifreniz en az 8 karakter, 1 büyük harf, 1 sayı ve 1 sembol (!@#$ vb.) içermelidir.', 'danger')
            return redirect(url_for('reset_password', token=token))

        user = Kullanici.query.filter_by(eposta=eposta).first()
        user.sifre_hash = generate_password_hash(sifre)
        db.session.commit()
        
        flash('Şifreniz başarıyla güncellendi! Artık yeni şifrenizle giriş yapabilirsiniz.', 'success')
        return redirect(url_for('login'))
        
    return render_template('auth/reset_password.html')

# ==========================================
# ÜYE (MÜŞTERİ) İŞLEMLERİ (USER ROUTES)
# ==========================================

@app.route('/dashboard')
@login_required
def dashboard():
    # Kullanıcının ana paneli. 
    # Kullanıcının aktif paketleri sorgulanır ve süresi bitenler otomatik pasife alınır.
    if current_user.rol == 'admin':
        return redirect(url_for('admin_dashboard'))
    if current_user.rol == 'trainer':
        return redirect(url_for('trainer_dashboard'))
        
    aktif_abonelikler = Abonelik.query.filter_by(kullanici_id=current_user.id, aktif_mi=True).all()
    # Süresi biten abonelikleri güncelle
    for sub in aktif_abonelikler:
        if sub.bitis_tarihi < datetime.utcnow():
            sub.aktif_mi = False
            db.session.commit()
            
    # Güncellenmiş listeyi tekrar çek
    aktif_abonelikler = Abonelik.query.filter_by(kullanici_id=current_user.id, aktif_mi=True).all()
    
    return render_template('user/dashboard.html', 
                           abonelikler=aktif_abonelikler, now=datetime.utcnow())

@app.route('/abonelik/<int:sub_id>/iade', methods=['POST'])
@login_required
def refund_subscription(sub_id):
    sub = Abonelik.query.get_or_404(sub_id)
    if sub.kullanici_id != current_user.id:
        flash('Yetkisiz işlem.', 'danger')
        return redirect(url_for('dashboard'))
        
    days_passed = (datetime.utcnow() - sub.baslangic_tarihi).days
    if days_passed <= 7:
        db.session.delete(sub)
        db.session.commit()
        flash('Aboneliğiniz başarıyla iptal edildi ve ücret iade süreciniz başlatıldı.', 'success')
    else:
        flash('İade süresi (7 gün) dolduğu için iptal işlemi yapılamıyor.', 'danger')
        
    return redirect(url_for('dashboard'))

@app.route('/abonelik/<int:sub_id>/dondur', methods=['POST'])
@login_required
def freeze_subscription(sub_id):
    sub = Abonelik.query.get_or_404(sub_id)
    if sub.kullanici_id != current_user.id:
        flash('Yetkisiz işlem.', 'danger')
        return redirect(url_for('dashboard'))
        
    if sub.paket.sure_ay < 6:
        flash('Sadece 6 aylık ve üzeri paketlerde dondurma işlemi yapılabilir.', 'warning')
        return redirect(url_for('dashboard'))
        
    expected_days = 30 * sub.paket.sure_ay
    actual_days = (sub.bitis_tarihi - sub.baslangic_tarihi).days
    
    if actual_days > expected_days + 5:
        flash('Bu aboneliği daha önce dondurduğunuz için tekrar dondurma hakkınız bulunmuyor.', 'danger')
    else:
        sub.bitis_tarihi = sub.bitis_tarihi + timedelta(days=30)
        db.session.commit()
        flash('Aboneliğiniz başarıyla 1 ay süreyle donduruldu (Bitiş tarihine +30 gün eklendi).', 'success')
        
    return redirect(url_for('dashboard'))

@app.route('/progress')
@login_required
def progress():
    # Üyenin fiziksel ölçülerini girdiği ve gelişim grafiklerini (Chart.js) görüntülediği sayfa.
    if current_user.rol != 'user':
        return redirect(url_for('dashboard'))
    
    gelisim_kayitlari = GelisimKaydi.query.filter_by(kullanici_id=current_user.id).order_by(GelisimKaydi.tarih.asc()).all()
    return render_template('user/progress.html', gelisim=gelisim_kayitlari)

@app.route('/my-program')
@login_required
def my_program():
    # Üyenin kendisine atanmış olan antrenman programını gördüğü sayfa.
    # Programı yazan eğitmen ve programın günleri (Pazartesi, Çarşamba vb.) listelenir.
    aktif_program = AntrenmanProgrami.query.filter_by(musteri_id=current_user.id).order_by(AntrenmanProgrami.id.desc()).first()
    antrenman_gecmisi = AntrenmanGecmisi.query.filter_by(kullanici_id=current_user.id).all()
    tamamlanan_gun_idler = [g.gun_id for g in antrenman_gecmisi]
    
    return render_template('user/program.html', 
                           program=aktif_program,
                           tamamlanan_gun_idler=tamamlanan_gun_idler)

@app.route('/api/check_capacity/<int:package_id>', methods=['GET'])
@login_required
def api_check_capacity(package_id):
    paket = Paket.query.get_or_404(package_id)
    active_subs_count = Abonelik.query.filter_by(paket_id=package_id, aktif_mi=True).count()
    if active_subs_count >= paket.kontenjan_limiti:
        return jsonify({"status": "full"})
    return jsonify({"status": "ok"})

@app.route('/buy/<int:package_id>', methods=['GET'])
@login_required
def buy_package(package_id):
    # Üyelerin seçtikleri paketi satın alma/abone olma işlemi.
    # Kontenjan doluluğu kontrol edilir, ödeme başarılı sayılırsa yeni abonelik başlatılır.
    if current_user.rol != 'user':
        flash('Sadece üyeler paket satın alabilir.', 'warning')
        return redirect(url_for('index'))
        
    paket = Paket.query.get_or_404(package_id)
    
    # Kontenjan kontrolü
    active_subs_count = Abonelik.query.filter_by(paket_id=package_id, aktif_mi=True).count()
    if active_subs_count >= paket.kontenjan_limiti:
        flash('Üzgünüz, bu paket için kontenjan dolmuştur.', 'danger')
        return redirect(url_for('index'))
        
    return render_template('user/checkout.html', paket=paket)

@app.route('/buy/<int:package_id>/confirm', methods=['POST'])
@login_required
def process_payment(package_id):
    if current_user.rol != 'user':
        flash('Sadece üyeler paket satın alabilir.', 'warning')
        return redirect(url_for('index'))
        
    paket = Paket.query.get_or_404(package_id)
    
    active_subs_count = Abonelik.query.filter_by(paket_id=package_id, aktif_mi=True).count()
    if active_subs_count >= paket.kontenjan_limiti:
        flash('Satın alma işlemi başarısız. Kontenjan doldu.', 'danger')
        return redirect(url_for('index'))
    
    # Ödeme Simülasyonu
    baslangic = datetime.utcnow()
    # Yaklaşık olarak ayları 30 gün kabul edelim
    bitis = baslangic + timedelta(days=30 * paket.sure_ay)
    
    yeni_abonelik = Abonelik(
        kullanici_id=current_user.id,
        paket_id=paket.id,
        baslangic_tarihi=baslangic,
        bitis_tarihi=bitis,
        aktif_mi=True
    )
    db.session.add(yeni_abonelik)
    db.session.commit()
    
    flash(f'{paket.ad} paketini başarıyla satın aldınız!', 'success')
    return redirect(url_for('dashboard'))

# --- USER PROGRESS ROUTES ---

@app.route('/user/progress', methods=['POST'])
@login_required
def add_progress():
    kilo = request.form.get('kilo')
    gogus = request.form.get('gogus')
    bel = request.form.get('bel')
    kol = request.form.get('kol')
    
    kayit = GelisimKaydi(
        kullanici_id=current_user.id,
        kilo=float(kilo) if kilo else None,
        gogus=float(gogus) if gogus else None,
        bel=float(bel) if bel else None,
        kol=float(kol) if kol else None
    )
    db.session.add(kayit)
    db.session.commit()
    flash('Gelişiminiz başarıyla kaydedildi!', 'success')
    return redirect(url_for('progress'))

@app.route('/user/workout/complete/<int:gun_id>', methods=['POST'])
@login_required
def complete_workout(gun_id):
    gun = AntrenmanGunu.query.get_or_404(gun_id)
    if gun.program.musteri_id != current_user.id:
        flash('Yetkisiz işlem.', 'danger')
        return redirect(url_for('dashboard'))
        
    gecmis = AntrenmanGecmisi(kullanici_id=current_user.id, gun_id=gun.id, tamamlandi_mi=True)
    db.session.add(gecmis)
    
    # Eğitmene bildirim gönder
    egitmen_id = gun.program.egitmen_id
    mesaj = f"{current_user.ad_soyad} adlı üyeniz '{gun.gun_adi}' antrenmanını tamamladı!"
    bildirim = Bildirim(alici_id=egitmen_id, mesaj=mesaj)
    db.session.add(bildirim)
    
    db.session.commit()
    flash(f'{gun.gun_adi} antrenmanını başarıyla tamamladınız!', 'success')
    return redirect(url_for('my_program'))

# --- TRAINER ROUTES ---

from functools import wraps

def trainer_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('Lütfen giriş yapın.', 'warning')
            return redirect(url_for('login'))
        if current_user.rol not in ['admin', 'trainer']:
            flash('Bu sayfaya erişim yetkiniz yok!', 'danger')
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function

# ==========================================
# EĞİTMEN İŞLEMLERİ (TRAINER ROUTES)
# ==========================================

@app.route('/trainer')
@trainer_required
def trainer_dashboard():
    clients = Kullanici.query.filter_by(rol='user').all()
    toplam_ogrenci = len(clients)
    toplam_program = AntrenmanProgrami.query.filter_by(egitmen_id=current_user.id).count()
    
    # Eğitmen puanını hesapla (Bildirimler üzerinden, veritabanı şeması değişmeden)
    rating_bildirimleri = Bildirim.query.filter(Bildirim.alici_id == current_user.id, Bildirim.mesaj.like('[RATING:%')).all()
    
    if rating_bildirimleri:
        toplam_puan = 0
        gecerli_oy = 0
        for b in rating_bildirimleri:
            try:
                puan_str = b.mesaj.split(':')[1].split(']')[0]
                puan = int(puan_str)
                toplam_puan += puan
                gecerli_oy += 1
            except:
                pass
        
        if gecerli_oy > 0:
            ortalama_puan = round(toplam_puan / gecerli_oy, 1)
            oy_sayisi = gecerli_oy
        else:
            ortalama_puan = 5.0
            oy_sayisi = 0
    else:
        ortalama_puan = 5.0
        oy_sayisi = 0
    
    return render_template('trainer/dashboard.html', 
                            clients=clients, 
                            toplam_ogrenci=toplam_ogrenci, 
                            toplam_program=toplam_program,
                            ortalama_puan=ortalama_puan,
                            oy_sayisi=oy_sayisi)

@app.route('/rate_trainer/<int:trainer_id>', methods=['POST'])
@login_required
def rate_trainer(trainer_id):
    # Veritabanına tablo eklememek için puanı Bildirim olarak kaydediyoruz.
    rating = request.form.get('rating', type=int)
    if rating and 1 <= rating <= 5:
        mesaj = f"[RATING:{rating}] Öğrencinizden yeni bir değerlendirme aldınız."
        bildirim = Bildirim(alici_id=trainer_id, mesaj=mesaj)
        db.session.add(bildirim)
        db.session.commit()
        flash('Eğitmene başarıyla puan verdiniz! Geri bildiriminiz için teşekkürler.', 'success')
    return redirect(request.referrer or url_for('dashboard'))

@app.route('/trainer/assign/<int:user_id>')
@trainer_required
def view_assign_program(user_id):
    client = Kullanici.query.get_or_404(user_id)
    return render_template('trainer/assign_program.html', client=client)

@app.route('/trainer/api/assign/<int:user_id>', methods=['POST'])
@trainer_required
def api_assign_program(user_id):
    # Seçilen üyeye yeni bir antrenman programı atama işleminin (API) yapıldığı route.
    # Gelen JSON verisi (günler, egzersizler, set ve tekrarlar) işlenip veritabanına kaydedilir.
    data = request.json
    program = AntrenmanProgrami(
        ad=data['program_ad'], 
        sure_hafta=data['sure_hafta'], 
        egitmen_id=current_user.id, 
        musteri_id=user_id
    )
    db.session.add(program)
    db.session.flush()
    
    for day_data in data.get('gunler', []):
        gun = AntrenmanGunu(program_id=program.id, gun_adi=day_data['gun_adi'])
        db.session.add(gun)
        db.session.flush()
        
        for ex in day_data.get('egzersizler', []):
            egzersiz = Egzersiz(
                gun_id=gun.id,
                ad=ex['ad'],
                set_sayisi=ex['set_sayisi'],
                tekrar=ex['tekrar'],
                agirlik=ex.get('agirlik', ''),
                notlar=ex.get('notlar', '')
            )
            db.session.add(egzersiz)
            
    # Müşteriye bildirim gönder
    mesaj = f"Eğitmeniniz {current_user.ad_soyad} size yeni bir program atadı: {program.ad}"
    bildirim = Bildirim(alici_id=user_id, mesaj=mesaj)
    db.session.add(bildirim)
            
    db.session.commit()
    return jsonify({"status": "success"})

@app.route('/trainer/client/<int:user_id>')
@trainer_required
def view_client_progress(user_id):
    client = Kullanici.query.get_or_404(user_id)
    program = AntrenmanProgrami.query.filter_by(musteri_id=user_id).order_by(AntrenmanProgrami.id.desc()).first()
    kayitlar = GelisimKaydi.query.filter_by(kullanici_id=user_id).order_by(GelisimKaydi.tarih.asc()).all()
    gecmis = AntrenmanGecmisi.query.filter_by(kullanici_id=user_id).order_by(AntrenmanGecmisi.tarih.desc()).all()
    return render_template('trainer/client_progress.html', client=client, program=program, kayitlar=kayitlar, gecmis=gecmis)

# ==========================================
# YÖNETİCİ İŞLEMLERİ (ADMIN ROUTES)
# ==========================================

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    # Sadece sistem yöneticilerinin (admin) giriş yapabildiği özel giriş sayfası.
    if current_user.is_authenticated:
        if current_user.rol == 'admin':
            return redirect(url_for('admin_dashboard'))
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        eposta = request.form.get('eposta')
        sifre = request.form.get('sifre')
        
        user = Kullanici.query.filter_by(eposta=eposta, rol='admin').first()
        if user and check_password_hash(user.sifre_hash, sifre):
            login_user(user)
            flash('Yönetici girişi başarılı!', 'success')
            next_page = request.args.get('next')
            return redirect(next_page or url_for('admin_dashboard'))
        else:
            flash('E-posta, şifre hatalı veya yönetici yetkiniz yok.', 'danger')
            
    return render_template('auth/admin_login.html')

from functools import wraps

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('Lütfen yönetici girişi yapın.', 'warning')
            return redirect(url_for('admin_login'))
        if current_user.rol != 'admin':
            flash('Bu sayfaya erişim yetkiniz yok!', 'danger')
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/admin')
@admin_required
def admin_dashboard():
    # Yönetici (Admin) ana paneli. 
    kullanici_sayisi = Kullanici.query.filter_by(rol='user').count()
    paket_sayisi = Paket.query.count()
    aktif_abonelikler = Abonelik.query.filter_by(aktif_mi=True).all()
    aktif_abonelik_sayisi = len(aktif_abonelikler)
    
    # Toplam kazanç hesaplama (Aktif aboneliklerin paket fiyatlarının toplamı)
    toplam_kazanc = sum(sub.paket.fiyat for sub in aktif_abonelikler if sub.paket)
    
    # Doluluk oranı hesaplama
    salon_kapasitesi = 250
    doluluk_orani = min(100, int((aktif_abonelik_sayisi / salon_kapasitesi) * 100))
    
    # Son 5 kayıt olan üye
    son_uyeler = Kullanici.query.filter_by(rol='user').order_by(Kullanici.id.desc()).limit(5).all()
    
    return render_template('admin/dashboard.html', 
                            user_count=kullanici_sayisi,
                            package_count=paket_sayisi,
                            sub_count=aktif_abonelik_sayisi,
                            toplam_kazanc=toplam_kazanc,
                            doluluk_orani=doluluk_orani,
                            salon_kapasitesi=salon_kapasitesi,
                            son_uyeler=son_uyeler)

@app.route('/admin/users', methods=['GET', 'POST'])
@admin_required
def admin_users():
    # Yöneticinin sistemdeki tüm üyeleri listelediği ve gerekirse silebildiği üye yönetim sayfası.
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'delete':
            user_id = request.form.get('id')
            user = Kullanici.query.get(user_id)
            if user and user.rol == 'user':
                try:
                    db.session.delete(user)
                    db.session.commit()
                    flash('Üye başarıyla silindi.', 'success')
                except Exception as e:
                    db.session.rollback()
                    flash('Üye silinemedi. Sistemde bu üyeye ait aktif abonelik veya antrenman kayıtları bulunuyor olabilir.', 'danger')
        elif action == 'ban':
            user_id = request.form.get('id')
            neden = request.form.get('neden')
            user = Kullanici.query.get(user_id)
            if user:
                user.yasakli_mi = True
                user.yasak_nedeni = neden
                db.session.commit()
                flash(f'{user.ad_soyad} yasaklandı.', 'warning')
        elif action == 'unban':
            user_id = request.form.get('id')
            user = Kullanici.query.get(user_id)
            if user:
                user.yasakli_mi = False
                user.yasak_nedeni = None
                db.session.commit()
                flash(f'{user.ad_soyad} yasağı kaldırıldı.', 'success')
        return redirect(url_for('admin_users'))
        
    kullanicilar = Kullanici.query.filter_by(rol='user').all()
    return render_template('admin/users.html', kullanicilar=kullanicilar)

@app.route('/admin/trainers', methods=['GET', 'POST'])
@admin_required
def admin_trainers():
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'add':
            ad_soyad = request.form.get('ad_soyad')
            eposta = request.form.get('eposta')
            sifre = request.form.get('sifre')
            
            if Kullanici.query.filter_by(eposta=eposta).first():
                flash('Bu e-posta adresi sistemde zaten kayıtlı.', 'danger')
            else:
                yeni_egitmen = Kullanici(
                    ad_soyad=ad_soyad,
                    eposta=eposta,
                    sifre_hash=generate_password_hash(sifre),
                    rol='trainer'
                )
                db.session.add(yeni_egitmen)
                db.session.commit()
                flash('Yeni eğitmen başarıyla eklendi.', 'success')
                
        elif action == 'delete':
            trainer_id = request.form.get('id')
            trainer = Kullanici.query.get(trainer_id)
            if trainer and trainer.rol == 'trainer':
                try:
                    db.session.delete(trainer)
                    db.session.commit()
                    flash('Eğitmen başarıyla silindi.', 'success')
                except Exception as e:
                    db.session.rollback()
                    flash('Eğitmen silinemedi. Sistemde bu eğitmene ait kayıtlı antrenman programları bulunuyor olabilir.', 'danger')
                    
        return redirect(url_for('admin_trainers'))

    egitmenler = Kullanici.query.filter_by(rol='trainer').all()
    return render_template('admin/trainers.html', egitmenler=egitmenler)

@app.route('/admin/subscriptions')
@admin_required
def admin_subscriptions():
    abonelikler = Abonelik.query.all()
    return render_template('admin/subscriptions.html', abonelikler=abonelikler, now=datetime.utcnow())

@app.route('/admin/subscriptions/export_active')
@admin_required
def export_active_subscriptions():
    import pandas as pd
    import io
    from flask import send_file
    
    now = datetime.utcnow()
    aktif_abonelikler = Abonelik.query.filter(Abonelik.aktif_mi == True, Abonelik.bitis_tarihi > now).all()

    data = []
    for sub in aktif_abonelikler:
        data.append({
            'ID': sub.id,
            'Kullanici Ad Soyad': sub.kullanici.ad_soyad,
            'E-posta': sub.kullanici.eposta,
            'Paket Adi': sub.paket.ad,
            'Kategori': sub.paket.kategori.ad,
            'Fiyat (TL)': sub.paket.fiyat,
            'Baslangic Tarihi': sub.baslangic_tarihi.strftime('%d.%m.%Y'),
            'Bitis Tarihi': sub.bitis_tarihi.strftime('%d.%m.%Y')
        })

    df = pd.DataFrame(data)
    output = io.BytesIO()
    
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Aktif Abonelikler')
        
        # Sütun genişliklerini otomatik ayarla
        worksheet = writer.sheets['Aktif Abonelikler']
        from openpyxl.utils import get_column_letter
        for idx, col in enumerate(df.columns):
            # Sütundaki en uzun veriyi veya başlığı bul
            series = df[col].astype(str)
            max_len = max(series.map(len).max() if not series.empty else 0, len(str(col))) + 2
            
            col_letter = get_column_letter(idx + 1)
            worksheet.column_dimensions[col_letter].width = max_len
            
    output.seek(0)
    
    return send_file(
        output,
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        as_attachment=True,
        download_name='aktif_abonelikler.xlsx'
    )

@app.route('/admin/categories', methods=['GET', 'POST'])
@admin_required
def admin_categories():
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'add':
            ad = request.form.get('ad')
            aciklama = request.form.get('aciklama')
            kat = Kategori(ad=ad, aciklama=aciklama)
            db.session.add(kat)
            db.session.commit()
            flash('Kategori başarıyla eklendi.', 'success')
        elif action == 'edit':
            kat_id = request.form.get('id')
            kat = Kategori.query.get(kat_id)
            if kat:
                kat.ad = request.form.get('ad')
                kat.aciklama = request.form.get('aciklama')
                db.session.commit()
                flash('Kategori başarıyla güncellendi.', 'success')
        elif action == 'delete':
            kat_id = request.form.get('id')
            kat = Kategori.query.get(kat_id)
            if kat:
                db.session.delete(kat)
                db.session.commit()
                flash('Kategori başarıyla silindi.', 'success')
        return redirect(url_for('admin_categories'))
        
    kategoriler = Kategori.query.all()
    return render_template('admin/categories.html', kategoriler=kategoriler)

@app.route('/admin/packages', methods=['GET', 'POST'])
@admin_required
def admin_packages():
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'add':
            kat_id = request.form.get('kategori_id')
            ad = request.form.get('ad')
            sure = int(request.form.get('sure_ay')) 
            fiyat = float(request.form.get('fiyat'))
            aciklama = request.form.get('aciklama')
            kontenjan = int(request.form.get('kontenjan_limiti'))
            
            p = Paket(kategori_id=kat_id, ad=ad, sure_ay=sure, fiyat=fiyat, 
                      aciklama=aciklama, kontenjan_limiti=kontenjan)
            db.session.add(p)
            db.session.commit()
            flash('Paket başarıyla eklendi.', 'success')
            
        elif action == 'edit':
            p_id = request.form.get('id')
            p = Paket.query.get(p_id)
            if p:
                p.kategori_id = request.form.get('kategori_id')
                p.ad = request.form.get('ad')
                p.sure_ay = int(request.form.get('sure_ay'))
                p.fiyat = float(request.form.get('fiyat'))
                p.aciklama = request.form.get('aciklama')
                p.kontenjan_limiti = int(request.form.get('kontenjan_limiti'))
                db.session.commit()
                flash('Paket başarıyla güncellendi.', 'success')
                
        elif action == 'delete':
            p_id = request.form.get('id')
            p = Paket.query.get(p_id)
            if p:
                db.session.delete(p)
                db.session.commit()
                flash('Paket başarıyla silindi.', 'success')
        return redirect(url_for('admin_packages'))
        
    paketler = Paket.query.all()
    kategoriler = Kategori.query.all()
    return render_template('admin/packages.html', paketler=paketler, kategoriler=kategoriler)

if __name__ == '__main__':
    app.run(debug=True)
