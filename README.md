
# Yaprak Hastalık Tespit Sistemi

Bu proje, yapay zekâ ve görüntü işleme teknikleri kullanarak bitki yapraklarındaki hastalıkları sınıflandırmayı amaçlamaktadır.

## Kullanılan Teknolojiler
- Python
- TensorFlow
- Keras
- CNN (Evrişimsel Sinir Ağları)
- NumPy
- Matplotlib
- Jupyter Notebook

## Veri Seti
PlantVillage veri seti kullanılmıştır.

- Toplam görsel: 54.306
- Sınıf sayısı: 38
- Eğitim verisi: 43.445
- Doğrulama verisi: 10.861

## Model
CNN tabanlı bir derin öğrenme modeli oluşturulmuş ve eğitilmiştir.

## İlk Eğitim Sonucu
- Epoch: 10
- Doğrulama doğruluğu: %91,29

## Proje Aşamaları
1. Veri setinin yüklenmesi ve incelenmesi
2. Görüntülerin ön işlenmesi
3. CNN modelinin oluşturulması ve eğitilmesi
4. Model performansının değerlendirilmesi
5. Yeni yaprak fotoğraflarıyla hastalık tahmini
6. Hastalıklar hakkında bilgilendirme ve öneriler

## Not
Model tahminleri kesin bitki hastalığı teşhisi yerine ön değerlendirme amacı taşır.
