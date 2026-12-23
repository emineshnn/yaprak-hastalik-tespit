# 🌿 LeafCare AI – Yapay Zekâ Destekli Bitki Hastalığı Tespit Sistemi

LeafCare AI, yapay zekâ ve görüntü işleme tekniklerini kullanarak bitki yapraklarındaki hastalıkları tespit etmeyi amaçlayan bir projedir.

Sistem, kullanıcı tarafından yüklenen yaprak fotoğrafını analiz ederek olası hastalık sınıfını tahmin eder. Derin öğrenme modelleriyle geliştirilen sistem, tahmin sonucunu ve güven oranını web arayüzü üzerinden kullanıcıya sunar.

## ✨ Proje Özellikleri

- 38 farklı bitki ve hastalık sınıfını sınıflandırma
- Yüklenen yaprak fotoğrafını analiz etme
- Yapay zekâ ile hastalık tahmini
- Tahmin güven oranını gösterme
- Hastalık hakkında bilgilendirme sunma
- Genel bitki bakım önerileri sağlama
- Düşük güven oranlı tahminlerde kullanıcıyı uyarma
- Flask tabanlı web arayüzü

## 🖥️ Proje Arayüzü

![LeafCare AI Ana Sayfa](static/images/leafcare-anasayfa.png)

## 🛠️ Kullanılan Teknolojiler

- Python
- TensorFlow
- Keras
- CNN (Evrişimsel Sinir Ağları)
- MobileNetV2
- Flask
- NumPy
- Matplotlib
- HTML
- CSS
- Jupyter Notebook

## 📊 Veri Seti

Projede PlantVillage veri seti kullanılmıştır.

| Veri Seti Bilgisi | Değer |
|---|---:|
| Toplam görsel sayısı | 54.306 |
| Sınıf sayısı | 38 |
| Eğitim görseli | 43.445 |
| Doğrulama görseli | 10.861 |

## 🧠 Geliştirilen Modeller

Projede iki farklı derin öğrenme yaklaşımı uygulanmıştır:

1. **CNN (Evrişimsel Sinir Ağı):** Yaprak görüntülerinden özellik öğrenerek hastalık sınıflandırması yapmak amacıyla geliştirilmiştir.
2. **MobileNetV2:** Transfer öğrenme yaklaşımı kullanılarak geliştirilen ve web uygulamasında tahmin yapmak için kullanılan modeldir.

### Model Performansları

| Model | Doğrulama Doğruluğu |
|---|---:|
| CNN | %91,29 |
| MobileNetV2 | %87,72 |

## ⚙️ Proje Aşamaları

1. PlantVillage veri setinin yüklenmesi ve incelenmesi
2. Görüntülerin ön işlenmesi
3. CNN modelinin oluşturulması ve eğitilmesi
4. MobileNetV2 modelinin oluşturulması ve eğitilmesi
5. Modellerin performanslarının değerlendirilmesi
6. Flask ile web uygulamasının geliştirilmesi
7. Kullanıcıdan yaprak fotoğrafı alınması
8. Eğitilen model ile hastalık tahmini yapılması
9. Tahmin sonuçlarının web arayüzünde gösterilmesi

## 🚀 Kurulum ve Çalıştırma

Projeyi bilgisayarınıza indirdikten sonra aşağıdaki adımları izleyebilirsiniz.

**1. Proje klasörüne girin:**

```bash
cd YaprakProje
```

**2. Gerekli kütüphaneleri yükleyin:**

```bash
pip install flask tensorflow numpy pillow matplotlib
```

**3. Flask uygulamasını başlatın:**

```bash
python app.py
```

**4. Tarayıcıdan aşağıdaki adresi açın:**

```text
http://127.0.0.1:5000
```

Web arayüzü açıldıktan sonra bir yaprak fotoğrafı yükleyerek hastalık tahmini yapabilirsiniz.

## 📁 Proje Yapısı

```text
YaprakProje/
│
├── app.py
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── images/
│       ├── yaprak.webp
│       └── leafcare-anasayfa.png
│
├── models/
│   ├── siniflar.json
│   └── model dosyaları
│
└── README.md
```

## ⚠️ Önemli Not

Model tarafından üretilen tahminler kesin bir bitki hastalığı teşhisi değildir. Tahmin güven oranı, modelin ilgili sınıfa verdiği skoru ifade eder ve kesinlik garantisi sunmaz. Özellikle düşük güven oranına sahip sonuçlar ön değerlendirme olarak ele alınmalıdır. Gerçek teşhis ve uygun mücadele yöntemi için bitki hastalıkları konusunda uzman görüşü alınmalıdır.

---

**Geliştirici:** Emine  
**Proje:** Görüntü İşleme ve Yapay Zekâ Projesi