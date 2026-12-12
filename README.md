# CHIRP module for the TYT TH-UV99 (UV-99)

Developer / Geliştirici: [trakiadigital.com](https://trakiadigital.com)

[English](#english) | [Türkçe](#türkçe)

## English

Adds the **TYT TH-UV99 / UV-99** to [CHIRP](https://chirpmyradio.com), so you can read and edit its channels and settings without the original TYT software.

### Status

| Function | State |
|---|---|
| Download from radio | Tested on a real UV-99 |
| Edit channels and settings | Tested on a saved radio image |
| Upload to radio | Worked on one UV-99 (one channel added, then read back). Use at your own risk |

Developed against CHIRP `next-20261211`.

### Use

1. Download `tyt_uv99.py`.
2. Close the TYT software so that the COM port is free.
3. In CHIRP, choose **File → Load Module** and select `tyt_uv99.py`. If the menu item is missing, turn on developer mode in the **Help** menu and restart CHIRP. Load the module again each time you start CHIRP.
4. Choose **Radio → Download from radio**, then your port, **TYT** and **TH-UV99**.

   ![TH-UV99 in the CHIRP model list](screenshot.png)

5. **Save this first download as a backup** before you change anything.
6. Edit, then choose **Radio → Upload to radio**. Do not unplug the cable or turn off the radio during the upload.

CHIRP warns you before it loads any module, because a module can run any code on your computer. The source here is open: read it before you load it.

Transmit only on frequencies you are licensed to use.

### Credits and license

TH-UV99 module developed by [trakiadigital.com](https://trakiadigital.com).

Built on CHIRP's `th_uv88.py` driver by James Berry and Jim Unroe. Licensed under the GNU GPL, version 2 or later. See [LICENSE](LICENSE) for the text of version 3. Not affiliated with TYT or the CHIRP project.

## Türkçe

[CHIRP](https://chirpmyradio.com) programına **TYT TH-UV99 / UV-99** desteği ekler. Kanalları ve ayarları orijinal TYT yazılımı olmadan okuyup düzenleyebilirsiniz.

### Durum

| İşlev | Durum |
|---|---|
| Radyodan indirme | Gerçek bir UV-99 ile denendi |
| Kanal ve ayar düzenleme | Kayıtlı radyo yedeği üzerinde denendi |
| Radyoya yükleme | Bir UV-99 ile çalıştı (bir kanal eklenip geri okundu). Risk size aittir |

CHIRP `next-20261211` sürümüyle geliştirildi.

### Kullanım

1. `tyt_uv99.py` dosyasını indirin.
2. COM portunun boşalması için TYT yazılımını kapatın.
3. CHIRP'te **File (Dosya) → Modül Yükle** ile `tyt_uv99.py` dosyasını seçin. Bu seçenek görünmüyorsa **Yardım** menüsünden geliştirici modunu açıp CHIRP'i yeniden başlatın. Modülü CHIRP'i her açtığınızda yeniden yükleyin.
4. **Telsiz → Telsizden indir** ile portunuzu, **TYT** ve **TH-UV99** modelini seçin.

   ![CHIRP model listesinde TH-UV99](screenshot.png)

5. Değişiklik yapmadan önce **bu ilk indirmeyi yedek olarak kaydedin**.
6. Düzenleyip **Telsiz → Telsize yükle** deyin. Yükleme sırasında kabloyu çıkarmayın, radyoyu kapatmayın.

Modüller bilgisayarınızda her türlü kodu çalıştırabildiği için CHIRP yüklemeden önce uyarı verir. Buradaki kaynak kod açıktır, yüklemeden önce okuyun.

Yalnızca kullanma izniniz olan frekanslarda gönderim yapın.

### Katkılar ve lisans

TH-UV99 modülünü geliştiren: [trakiadigital.com](https://trakiadigital.com).

CHIRP'in James Berry ve Jim Unroe tarafından yazılan `th_uv88.py` sürücüsü üzerine kuruludur. GNU GPL sürüm 2 veya sonrası ile lisanslanmıştır. Sürüm 3'ün metni [LICENSE](LICENSE) dosyasındadır. TYT veya CHIRP projesiyle resmî bir bağlantısı yoktur.
