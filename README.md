# simulasi-lampu-merah-adaptif

Simulasi simpang empat untuk membandingkan lampu lalu lintas waktu tetap dan kontroler adaptif Q-learning (tabular, tanpa dependensi berat).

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
