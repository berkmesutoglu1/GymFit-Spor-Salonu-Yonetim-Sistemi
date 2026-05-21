-- MariaDB dump 10.19  Distrib 10.4.32-MariaDB, for Win64 (AMD64)
--
-- Host: localhost    Database: gym
-- ------------------------------------------------------
-- Server version	10.4.32-MariaDB

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `abonelik`
--

DROP TABLE IF EXISTS `abonelik`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `abonelik` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `kullanici_id` int(11) NOT NULL,
  `paket_id` int(11) NOT NULL,
  `baslangic_tarihi` datetime DEFAULT NULL,
  `bitis_tarihi` datetime NOT NULL,
  `aktif_mi` tinyint(1) DEFAULT NULL,
  `odeme_tarihi` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `kullanici_id` (`kullanici_id`),
  KEY `paket_id` (`paket_id`),
  CONSTRAINT `abonelik_ibfk_1` FOREIGN KEY (`kullanici_id`) REFERENCES `kullanici` (`id`),
  CONSTRAINT `abonelik_ibfk_2` FOREIGN KEY (`paket_id`) REFERENCES `paket` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=15 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `abonelik`
--

LOCK TABLES `abonelik` WRITE;
/*!40000 ALTER TABLE `abonelik` DISABLE KEYS */;
INSERT INTO `abonelik` VALUES (1,3,1,'2026-05-05 18:03:51','2026-06-04 18:03:51',1,'2026-05-05 18:03:51'),(10,5,3,'2026-05-06 16:11:21','2026-12-02 16:11:21',1,'2026-05-06 16:11:21'),(11,6,1,'2026-05-06 21:24:54','2026-06-05 21:24:54',1,'2026-05-06 21:24:54'),(12,6,1,'2026-05-07 07:06:08','2026-06-06 07:06:08',1,'2026-05-07 07:06:08'),(14,7,2,'2026-05-21 15:42:59','2026-08-19 15:42:59',1,'2026-05-21 15:42:59');
/*!40000 ALTER TABLE `abonelik` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `antrenman_gecmisi`
--

DROP TABLE IF EXISTS `antrenman_gecmisi`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `antrenman_gecmisi` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `kullanici_id` int(11) NOT NULL,
  `gun_id` int(11) NOT NULL,
  `tarih` datetime DEFAULT NULL,
  `tamamlandi_mi` tinyint(1) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `kullanici_id` (`kullanici_id`),
  KEY `gun_id` (`gun_id`),
  CONSTRAINT `antrenman_gecmisi_ibfk_1` FOREIGN KEY (`kullanici_id`) REFERENCES `kullanici` (`id`),
  CONSTRAINT `antrenman_gecmisi_ibfk_2` FOREIGN KEY (`gun_id`) REFERENCES `antrenman_gunu` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `antrenman_gecmisi`
--

LOCK TABLES `antrenman_gecmisi` WRITE;
/*!40000 ALTER TABLE `antrenman_gecmisi` DISABLE KEYS */;
INSERT INTO `antrenman_gecmisi` VALUES (1,3,1,'2026-05-05 19:08:45',1),(2,7,2,'2026-05-21 15:47:06',1);
/*!40000 ALTER TABLE `antrenman_gecmisi` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `antrenman_gunu`
--

DROP TABLE IF EXISTS `antrenman_gunu`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `antrenman_gunu` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `program_id` int(11) NOT NULL,
  `gun_adi` varchar(50) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `program_id` (`program_id`),
  CONSTRAINT `antrenman_gunu_ibfk_1` FOREIGN KEY (`program_id`) REFERENCES `antrenman_programi` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `antrenman_gunu`
--

LOCK TABLES `antrenman_gunu` WRITE;
/*!40000 ALTER TABLE `antrenman_gunu` DISABLE KEYS */;
INSERT INTO `antrenman_gunu` VALUES (1,1,'Gün 1'),(2,2,'Gün 1');
/*!40000 ALTER TABLE `antrenman_gunu` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `antrenman_programi`
--

DROP TABLE IF EXISTS `antrenman_programi`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `antrenman_programi` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `ad` varchar(100) NOT NULL,
  `sure_hafta` int(11) NOT NULL,
  `egitmen_id` int(11) NOT NULL,
  `musteri_id` int(11) NOT NULL,
  `olusturulma_tarihi` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `egitmen_id` (`egitmen_id`),
  KEY `musteri_id` (`musteri_id`),
  CONSTRAINT `antrenman_programi_ibfk_1` FOREIGN KEY (`egitmen_id`) REFERENCES `kullanici` (`id`),
  CONSTRAINT `antrenman_programi_ibfk_2` FOREIGN KEY (`musteri_id`) REFERENCES `kullanici` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `antrenman_programi`
--

LOCK TABLES `antrenman_programi` WRITE;
/*!40000 ALTER TABLE `antrenman_programi` DISABLE KEYS */;
INSERT INTO `antrenman_programi` VALUES (1,'1.Ay Başlangıç Programı',4,2,3,'2026-05-05 19:04:21'),(2,'1.Ay Başlangıç Programı',4,2,7,'2026-05-21 15:46:17');
/*!40000 ALTER TABLE `antrenman_programi` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `bildirim`
--

DROP TABLE IF EXISTS `bildirim`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `bildirim` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `alici_id` int(11) NOT NULL,
  `mesaj` varchar(255) NOT NULL,
  `okundu_mu` tinyint(1) DEFAULT NULL,
  `tarih` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `alici_id` (`alici_id`),
  CONSTRAINT `bildirim_ibfk_1` FOREIGN KEY (`alici_id`) REFERENCES `kullanici` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `bildirim`
--

LOCK TABLES `bildirim` WRITE;
/*!40000 ALTER TABLE `bildirim` DISABLE KEYS */;
INSERT INTO `bildirim` VALUES (1,3,'Eğitmeniniz Örnek Eğitmen size yeni bir program atadı: 1.Ay Başlangıç Programı',0,'2026-05-05 19:04:21'),(2,2,'Deneme Deneme adlı üyeniz \'Gün 1\' antrenmanını tamamladı!',0,'2026-05-05 19:08:45'),(3,2,'[RATING:5] Öğrencinizden yeni bir değerlendirme aldınız.',1,'2026-05-05 19:08:54'),(4,7,'Eğitmeniniz Örnek Eğitmen size yeni bir program atadı: 1.Ay Başlangıç Programı',0,'2026-05-21 15:46:17'),(5,2,'Berk Mesutoğlu adlı üyeniz \'Gün 1\' antrenmanını tamamladı!',0,'2026-05-21 15:47:06'),(6,2,'[RATING:4] Öğrencinizden yeni bir değerlendirme aldınız.',0,'2026-05-21 15:47:09');
/*!40000 ALTER TABLE `bildirim` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `egzersiz`
--

DROP TABLE IF EXISTS `egzersiz`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `egzersiz` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `gun_id` int(11) NOT NULL,
  `ad` varchar(100) NOT NULL,
  `set_sayisi` int(11) NOT NULL,
  `tekrar` varchar(50) NOT NULL,
  `agirlik` varchar(50) DEFAULT NULL,
  `notlar` text DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `gun_id` (`gun_id`),
  CONSTRAINT `egzersiz_ibfk_1` FOREIGN KEY (`gun_id`) REFERENCES `antrenman_gunu` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `egzersiz`
--

LOCK TABLES `egzersiz` WRITE;
/*!40000 ALTER TABLE `egzersiz` DISABLE KEYS */;
INSERT INTO `egzersiz` VALUES (1,1,'Eliptik Bisiklet',3,'12','3',''),(2,2,'Bulgarian Split Squat',3,'12','5','5');
/*!40000 ALTER TABLE `egzersiz` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `gelisim_kaydi`
--

DROP TABLE IF EXISTS `gelisim_kaydi`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `gelisim_kaydi` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `kullanici_id` int(11) NOT NULL,
  `tarih` datetime DEFAULT NULL,
  `kilo` float DEFAULT NULL,
  `gogus` float DEFAULT NULL,
  `bel` float DEFAULT NULL,
  `kol` float DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `kullanici_id` (`kullanici_id`),
  CONSTRAINT `gelisim_kaydi_ibfk_1` FOREIGN KEY (`kullanici_id`) REFERENCES `kullanici` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `gelisim_kaydi`
--

LOCK TABLES `gelisim_kaydi` WRITE;
/*!40000 ALTER TABLE `gelisim_kaydi` DISABLE KEYS */;
INSERT INTO `gelisim_kaydi` VALUES (1,3,'2026-05-05 19:11:28',75.5,102,85,38),(2,5,'2026-05-21 15:30:36',75,102,85,38),(3,7,'2026-05-21 15:42:26',75,102,86,38);
/*!40000 ALTER TABLE `gelisim_kaydi` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `kategori`
--

DROP TABLE IF EXISTS `kategori`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `kategori` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `ad` varchar(50) NOT NULL,
  `aciklama` text DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `kategori`
--

LOCK TABLES `kategori` WRITE;
/*!40000 ALTER TABLE `kategori` DISABLE KEYS */;
INSERT INTO `kategori` VALUES (4,'Fitness & Vücut Geliştirme','Serbest ağırlıklar ve makineler ile güç antrenmanları.'),(5,'Kardiyo & Yağ Yakımı','Koşu bantları, bisikletler ve eliptik cihazlarla kondisyon artırımı.'),(6,'Pilates & Yoga','Esneklik, denge ve core bölgesi güçlendirme çalışmaları.'),(7,'VIP Özel Ders','Birebir eğitmen eşliğinde hedefe yönelik özel antrenmanlar.');
/*!40000 ALTER TABLE `kategori` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `kullanici`
--

DROP TABLE IF EXISTS `kullanici`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `kullanici` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `ad_soyad` varchar(100) NOT NULL,
  `eposta` varchar(120) NOT NULL,
  `sifre_hash` varchar(256) NOT NULL,
  `rol` varchar(20) DEFAULT NULL,
  `olusturulma_tarihi` datetime DEFAULT NULL,
  `yasakli_mi` tinyint(1) DEFAULT 0,
  `yasak_nedeni` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `eposta` (`eposta`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `kullanici`
--

LOCK TABLES `kullanici` WRITE;
/*!40000 ALTER TABLE `kullanici` DISABLE KEYS */;
INSERT INTO `kullanici` VALUES (1,'Sistem Yöneticisi','admin@gym.com','scrypt:32768:8:1$AZobIlxXv6CD5bbM$9921e717cae3685fe221df6e528476193841f47d8aa10f29e6c0da5a68f58a6849fef34481d3b3fce2103a26699b099af3ec44ab40b912d40c3b07b78ba9fc75','admin','2026-05-05 17:48:26',0,NULL),(2,'Örnek Eğitmen','egitmen@gym.com','scrypt:32768:8:1$6sdWI5t3xSuKyekw$03491fb92a52e79383b0ab9bfb3478437941bd5a6a7c8277b11dcceface6a342302431b15919151f7d53b0c2df4764a5963377343dbab5627ef0ef4d33cbc057','trainer','2026-05-05 17:52:02',0,NULL),(3,'Deneme Deneme','deneme@gmail.com','scrypt:32768:8:1$nOClbkvQ0FK8m3hH$2678d8a71fa45c52fa29dd67a573abf9e4968950c14886fdd6d712c53270c5a27d215220facb1fab6cccc9445eba00dd99f068e9ad7d6dde829e0113d36664b2','user','2026-05-05 18:02:57',0,NULL),(5,'Deneme2 Deneme2','deneme2@gmail.com','scrypt:32768:8:1$XZ09cCaFNtR9q1s8$7f88142d5e096a42386d2aeddd06702f67e0152ec6bc5afa8e6014e5d9e9c22319b61a1ea0f3b77ed63f104ae1118909dbc151258a7a792388ca2791a9465600','user','2026-05-06 16:08:27',0,NULL),(6,'Deneme Hesabı','denemedeneme838282@gmail.com','scrypt:32768:8:1$nl2rgOJKlHJ0QM92$a097b760f827eb8e65e5ace5a6e489a1a9ecbe3dec7097d3a97a5fc477fb4767f7ab712404400599c1dcee9959ed56ffbe30e2bf5f242e351803d4cfa17b6862','user','2026-05-06 21:21:21',0,NULL),(7,'Berk Mesutoğlu','berkmesutoglu525@gmail.com','scrypt:32768:8:1$7k3iv7hZvxzavByH$7e7f846998755b7d21861e6e2b5054ac1e4adf60dddf3ea407e88bd6e1cf398dcad915aea345790603194de4ec5572d92744dede3eea76abc422c1ca3806d4d0','user','2026-05-21 15:40:13',0,NULL);
/*!40000 ALTER TABLE `kullanici` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `paket`
--

DROP TABLE IF EXISTS `paket`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `paket` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `kategori_id` int(11) NOT NULL,
  `ad` varchar(100) NOT NULL,
  `sure_ay` int(11) NOT NULL,
  `fiyat` float NOT NULL,
  `aciklama` text DEFAULT NULL,
  `kontenjan_limiti` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `kategori_id` (`kategori_id`),
  CONSTRAINT `paket_ibfk_1` FOREIGN KEY (`kategori_id`) REFERENCES `kategori` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `paket`
--

LOCK TABLES `paket` WRITE;
/*!40000 ALTER TABLE `paket` DISABLE KEYS */;
INSERT INTO `paket` VALUES (1,4,'1 Aylık Başlangıç Paketi',1,600,'Spora yeni başlayanlar için ideal 1 aylık deneme ve adaptasyon paketi.',70),(2,4,'3 Aylık Gelişim Paketi',3,1500,'Düzenli antrenman ile gözle görülür sonuçlar almak isteyenler için 3 aylık avantajlı paket.',50),(3,4,'6 Aylık Pro Paket',6,2700,'Uzun vadeli hedef belirleyenler için en ekonomik 6 aylık fitness paketi.',40),(4,5,'Sınırsız Kardiyo Paketi (Aylık)',1,500,'Sadece kardiyo cihazlarını kullanarak kilo vermek isteyenler için özel paket.',30),(5,6,'Grup Pilates (12 Ders)',1,800,'Haftada 3 gün, uzman eğitmen eşliğinde 15 kişilik grup pilates dersleri.',15),(6,6,'Aylık Yoga Üyeliği',1,750,'Zihin ve beden dengesini sağlamak isteyenler için sınırsız yoga seanslarına katılım.',20),(7,7,'VIP Birebir (1 Ay)',1,3500,'Özel eğitmen eşliğinde, tamamen size özel programla birebir VIP antrenman deneyimi.',5);
/*!40000 ALTER TABLE `paket` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-05-21 18:47:09
