# 4. Hafta — İlk Uygulamalı ROS 2 (Foxy)

Uludağ Üniversitesi Yapay Zeka Topluluğu (TALOSLU OLMAK) 4. hafta ROS 2 uygulamaları ve proje görevi deposudur.

## Klasör Yapısı

- `hafta4_notlar.md`: ROS 2 komutları, workspace klasörleri ve uygulama notları.
- `turtlesim_baslat.launch.py`: `turtlesim_node` ve `turtle_teleop_key` düğümlerini tek seferde başlatan launch dosyası.
- `src/ilk_paket/`: Temel `String` publisher (`/sohbet`) ve subscriber paketi.
- `src/otonom_karar/`: Araç hızı (`/arac_hizi`) ve engel mesafesi (`/engel_mesafesi`) topic'lerini kullanarak `/karar` topic'ine sürüş kararı (`devam`, `yavasla`, `fren`) yayınlayan proje görevi paketi.

## Kurulum ve Derleme

```bash
source /opt/ros/foxy/setup.bash
colcon build
source install/setup.bash
```

## Çalıştırma

### 1) Turtlesim
```bash
ros2 launch turtlesim_baslat.launch.py
```

### 2) İlk Publisher ve Subscriber (`ilk_paket`)
```bash
# Terminal 1
ros2 run ilk_paket yayinci

# Terminal 2
ros2 run ilk_paket dinleyici
```

### 3) Proje Görevi (`otonom_karar`)
```bash
# Terminal 1
ros2 run otonom_karar sensor

# Terminal 2
ros2 run otonom_karar karar

# Terminal 3
ros2 topic echo /karar
```
