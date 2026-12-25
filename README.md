# simulasi-lampu-merah-adaptif

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Transportasi%20%26%20Mobilitas-6366F1?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Simulasi simpang empat untuk membandingkan lampu lalu lintas waktu tetap dan kontroler adaptif Q-learning (tabular, tanpa dependensi berat).

![Preview simulasi-lampu-merah-adaptif](assets/preview.png)

## Struktur Proyek

```
simulasi-lampu-merah-adaptif/
├── .gitignore
├── requirements.txt
├── configs/
│   ├── lanes.json
├── src/
│   ├── benchmark.py
│   ├── fixed_timer.py
│   ├── intersection_env.py
│   ├── qlearning_controller.py
│   ├── vehicle_spawner.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/benchmark.py
```

Parameter laju kedatangan, saturasi, dan jumlah episode ada di `configs/lanes.json`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
