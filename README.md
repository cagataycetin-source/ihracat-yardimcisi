# İhracat Yardımcısı

Türkiye'den ihracat yapmak isteyen üretici ve toptancılar için ücretsiz araştırma, mesaj taslağı ve katalog yardımı. Ürününüzü hangi ülkelere satabileceğinizi araştırır, alıcı adayı bulur, yazacağınız mesajı ve kataloğu hazırlamaya yardım eder.

**Müşteri garantisi vermez, sizin yerinize hiçbir mesaj göndermez.**

> **Deneme sürümü.** Ülke, kural ve firma bulma adımları farklı yapay zekâlarda denendi. Puanlama, mesaj ve katalog adımları baştan sona henüz denenmedi. Yapay zekâ hata yapabilir: bir firmaya yazmadan önce sitesini, ürününü ve iletişim bilgisini kendiniz kontrol edin.

## Hangisi bana uygun?

Üç parça birbirinden bağımsızdır; size uyanı alın. Emin değilseniz ilkiyle başlayın.

| Dosya | Kimin için | Ne gerekir |
|---|---|---|
| [1-komut.md](1-komut.md) | **Herkes.** Metni kopyalayıp yapay zekâya yapıştırırsınız | Web'de arama yapabilen bir yapay zekâ |
| [2-katalog.html](2-katalog.html) | Kendi fotoğraflarıyla ürün föyü veya 12 modellik katalog isteyenler | Yalnız tarayıcı |
| [3-skill-ihracat-yardimcisi.zip](3-skill-ihracat-yardimcisi.zip) | Claude Code kullananlar | Claude Code; ülke tablosu için Python 3 |

**İndirmek için:** dosyaya tıklayın, açılan sayfada sağ üstteki indirme düğmesine (Download raw file) basın. Hepsini birden almak için yeşil **Code** düğmesinden **Download ZIP** seçin.

## Komut metni
[1-komut.md](1-komut.md) sayfasını açın, kutudaki metni kopyalayın, yapay zekâya yapıştırın ve köşeli parantezleri doldurun. Müşteri adı, fiyat veya şifre yazmayın.

## Katalog sayfası
1. `2-katalog.html` dosyasını indirip çift tıklayın. İnternetsiz çalışır, fotoğraflar bilgisayarınızdan çıkmaz.
2. Model tablosunu yapıştırın: Kod, Ad, Kumaş, Beden, Renk.
3. Fotoğrafları seçin. Dosya adı model koduyla başlamalı: `A100.jpg`, `A100-2.jpg`.
4. En çok 12 model işaretleyin, dili seçin, PDF olarak kaydedin.

Yalnız kullanım hakkı sizde olan gerçek ürün fotoğraflarını kullanın. Sayfa bugüne kadar yalnız Chrome'da denendi.

## Claude Code skill'i
ZIP içindeki `ihracat-yardimcisi` klasörünü `.claude/skills/` içine çıkarın, yeni oturumda "ihracat yardımcısını çalıştır: ürünüm ..." yazın. Aynı yöntemi izler; ülke tablosunu BM Comtrade'den kendisi çeker. Excel çıktısı için `pip install openpyxl` gerekir. Kodlar Comtrade'e yalnız HS kodu ve yıl gönderir; verinin kullanım koşulları Comtrade'e aittir. Kodları okumak isteyenler için aynı dosyalar [ihracat-yardimcisi](ihracat-yardimcisi) klasöründedir.

## Sorun mu buldunuz?
**Issues** bölümünden yazın: hangi yapay zekâyı kullandınız, hangi adımda takıldınız? Müşteri veya firma bilgisi eklemeyin.

## Kaynak
Fikir, sosyal medyada "BE İhracat Masası" adıyla anlatılan bir çalışmadan esinlendi. Bu paket ondan bağımsızdır, onunla bir bağlantısı yoktur.

Lisans: [MIT](LICENSE). Serbestçe kullanabilir, değiştirebilir ve paylaşabilirsiniz; garanti verilmez.
