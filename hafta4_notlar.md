# 4. Hafta — İlk Uygulamalı ROS 2 Notlarım

## 1. ROS 2 Temel Kavramlar
- **Node (Düğüm):** Sistem içinde tek bir görevi üstlenen bağımsız çalışan programdır (örneğin sensör verisi okuyan node veya karar veren node).
- **Topic (Konu):** Node'ların birbiriyle veri alışverişi yaptığı isimlendirilmiş iletişim kanalıdır.
- **Publisher (Yayıncı):** Belirli bir topic üzerine düzenli olarak veya olay anında mesaj gönderen node'dur.
- **Subscriber (Abone/Dinleyici):** Belirli bir topic'i dinleyip oraya düşen mesajları alan node'dur.
- **Message (Mesaj):** Topic üzerinden taşınan verinin tipidir (`std_msgs/msg/String`, `std_msgs/msg/Float32`, `geometry_msgs/msg/Twist` vb.).

---

## 2. Bu Haftaki Komutlar ve Ne İşe Yaradıkları

| Komut | Ne İşe Yarar? |
|---|---|
| `source /opt/ros/foxy/setup.bash` | Sistemdeki ROS 2 Foxy ortamını (komutları ve kütüphaneleri) mevcut terminale yükler (**underlay**). `.bashrc` içine eklendiyse her yeni terminalde otomatik çalışır. |
| `printenv ROS_DISTRO` | `ROS_DISTRO` ortam değişkenini ekrana yazdırır. Çıktı `foxy` ise ROS 2 ortamının terminalde aktif olduğu doğrulanır. |
| `mkdir -p ~/ros2_ws/src` | Çalışma alanı (`ros2_ws`) ve içindeki kaynak kod klasörünü (`src`) tek seferde oluşturur (`-p` üst klasör yoksa onu da açar). |
| `colcon build` | Workspace ana klasöründe çalıştırılır; `src/` altındaki paketleri bulup derler. Sadece tek bir paketi derlemek için `colcon build --packages-select <paket_adi>` kullanılır. |
| `source install/setup.bash` | Kendi workspace'imizde derlediğimiz paketleri terminale tanıtır (**overlay**). Yeni paket oluşturduktan veya derledikten sonra `ros2 run` ile çalıştırabilmek için gereklidir. |
| `ros2 run <paket> <node>` | Belirtilen paketin içindeki belirli bir node'u (programı) çalıştırır. |
| `ros2 launch <dosya.launch.py>` | Birden fazla node'u tek seferde başlatmak için launch dosyasını çalıştırır. |
| `ros2 node list` | O anda ROS 2 ağında aktif olarak çalışan tüm node'ları listeler. |
| `ros2 topic list` | O anda aktif olan tüm topic'leri (iletişim kanallarını) listeler. |
| `ros2 topic echo <topic_adi>` | Belirtilen topic üzerinden akan mesajları canlı olarak terminale yazdırır. |
| `ros2 topic info <topic_adi>` | Bir topic'in mesaj tipini, kaç yayıncısı (`Publisher`) ve kaç dinleyicisi (`Subscription`) olduğunu gösterir. |
| `rqt_graph` | Çalışan node'ları ve aralarındaki topic bağlantılarını görsel bir akış diyagramı olarak açar. |
| `ros2 pkg create --build-type ament_python <paket_adi> --dependencies rclpy std_msgs` | `~/ros2_ws/src` içinde Python tabanlı (`ament_python`) yeni bir ROS 2 paketi oluşturur ve `package.xml` dosyasına `rclpy` ile `std_msgs` bağımlılıklarını ekler. |

---

## 3. Workspace Klasörleri (`src`, `build`, `install`, `log`) Ne İşe Yarar?

`~/ros2_ws` içinde `colcon build` çalıştırıldığında 4 temel klasör yapısı oluşur:

- **`src/` (Source):** Kendi yazdığımız veya dışarıdan eklediğimiz ROS 2 paketlerinin ve kaynak kodların bulunduğu klasördür. Kodlarımızı buraya yazarız.
- **`build/`:** Derleme sırasında oluşturulan ara dosyaların ve geçici derleme çıktılarının tutulduğu klasördür.
- **`install/`:** Paketlerin derlenmiş, çalıştırılmaya hazır hallerini ve terminale paketlerimizi tanıtan `setup.bash` dosyasını içerir.
- **`log/`:** Derleme ve çalıştırma işlemlerine ait kayıtların (hata, uyarı ve süreç loglarının) saklandığı klasördür.

---

## 4. Turtlesim İncelemesi (Kim Yayınlıyor, Kim Dinliyor?)

`turtlesim_node` ve `turtle_teleop_key` birlikte çalıştırıldığında arka plandaki iletişim şu şekildedir:

- **`/teleop_turtle` node'u:** Klavyeden basılan yön ve dönüş tuşlarını okuyup hız komutuna (`geometry_msgs/msg/Twist`) çevirir ve **`/turtle1/cmd_vel`** topic'ine **yayınlar (Publisher)**.
- **`/turtlesim` node'u:**
  - **`/turtle1/cmd_vel`** topic'ini **dinler (Subscriber)** ve gelen hız değerlerine göre kaplumbağayı ekranda hareket ettirir.
  - Kaplumbağanın anlık konumunu (`x`, `y`, `theta`) ve hızını **`/turtle1/pose`** topic'ine **yayınlar (Publisher)**.
- **`ros2 topic echo /turtle1/pose`:** `/turtle1/pose` topic'ini dinleyip kaplumbağanın değişen koordinatlarını terminale yazdırır.

---

## 5. Python ile Publisher / Subscriber (`ilk_paket`) ve Proje Görevi (`otonom_karar`)

### Paket Dosyalarının Rolü
- **`package.xml`:** Paketin adını, açıklamasını ve bağımlılıklarını (`<depend>rclpy</depend>`, `<depend>std_msgs</depend>`) tanımlar.
- **`setup.py`:** `entry_points` içindeki `console_scripts` listesi sayesinde Python dosyalarımızdaki `main` fonksiyonlarını `ros2 run` ile çalıştırılabilir komutlara bağlar.

### `ilk_paket` (İlk Publisher & Subscriber)
- `mesaj_yayinci` node'u `create_publisher` ve `create_timer(1.0, ...)` kullanarak `/sohbet` topic'ine saniyede bir `String` mesajı yayınlar.
- `mesaj_dinleyici` node'u `create_subscription` ile `/sohbet` topic'ini dinler ve gelen mesajı callback fonksiyonu üzerinden ekrana yazdırır.

### `otonom_karar` (Proje Görevi)
- **`sensor_node`:** İki ayrı publisher kullanarak `/arac_hizi` (`Float32`) ve `/engel_mesafesi` (`Float32`) topic'lerine saniyede bir sensör verisi yayınlar.
- **`karar_node`:** `/arac_hizi` ve `/engel_mesafesi` topic'lerini dinler. `arac_fonksiyonlari.py` içindeki `hiz_degerlendir`, `engel_degerlendir` ve `karar_ver` fonksiyonlarını çağırarak üretilen sürüş kararını (`devam`, `yavasla` veya `fren`) `/karar` (`String`) topic'ine yayınlar.
- Üçüncü bir terminalde `ros2 topic echo /karar` komutuyla verilen kararlar anlık olarak izlenir.
