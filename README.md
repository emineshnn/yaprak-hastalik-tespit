\# 🌿 Yaprak Hastalık Tespit Sistemi



Bu proje, yapay zekâ ve görüntü işleme teknikleri kullanarak bitki yapraklarındaki hastalıkları sınıflandırmayı amaçlamaktadır. Sistem, yaprak fotoğraflarını analiz ederek bitki türünü ve olası hastalık sınıfını tahmin eder.



\## Kullanılan Teknolojiler

\- Python

\- TensorFlow

\- Keras

\- CNN (Evrişimsel Sinir Ağları)

\- MobileNetV2

\- NumPy

\- Matplotlib

\- Jupyter Notebook



\## Veri Seti



Projede PlantVillage veri seti kullanılmıştır.



\- Toplam görsel: 54.306

\- Sınıf sayısı: 38

\- Eğitim verisi: 43.445

\- Doğrulama verisi: 10.861



\## Geliştirilen Modeller



Projede iki farklı derin öğrenme yaklaşımı kullanılmıştır:



1\. CNN (Evrişimsel Sinir Ağı)

2\. MobileNetV2 (Transfer Öğrenme)



\## Model Sonuçları



\*\*CNN modeli:\*\*

\- Doğrulama doğruluğu: %91,29



\*\*MobileNetV2 modeli:\*\*

\- Tam doğrulama veri setindeki doğruluk: %87,72



\## Proje Özellikleri

\- 38 farklı bitki sınıfını tanıma

\- Yaprak fotoğrafından hastalık tahmini

\- Tahmin olasılığını gösterme

\- Hastalık türü ve açıklaması sunma

\- Genel bitki bakım önerileri verme

\- Düşük güven oranında kullanıcıyı uyarma



\## Proje Aşamaları

1\. Veri setinin yüklenmesi ve incelenmesi

2\. Görüntülerin ön işlenmesi

3\. CNN modelinin oluşturulması ve eğitilmesi

4\. MobileNetV2 modelinin oluşturulması ve eğitilmesi

5\. Model performanslarının değerlendirilmesi

6\. Yeni yaprak fotoğraflarıyla hastalık tahmini

7\. Hastalıklar hakkında bilgilendirme ve genel öneriler



\## Kullanım



Proje Jupyter Notebook ortamında çalıştırılmaktadır. `yaprak\_hastalık\_tespit.ipynb` dosyası açılarak hücreler sırasıyla çalıştırılabilir.



\## Önemli Not



Modelin tahminleri kesin bir bitki hastalığı teşhisi değildir. Özellikle düşük tahmin güveninde sonuçlar yalnızca ön değerlendirme olarak ele alınmalıdır. Gerçek hastalık teşhisi ve uygun mücadele yöntemi için uzman görüşü alınmalıdır.

