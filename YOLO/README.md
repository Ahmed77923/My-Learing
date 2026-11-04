# 🏍️ كشف الخوذة لسائقي الدراجات النارية (الموتو) في رواندا باستخدام YOLO

نظام رؤية حاسوبية (Computer Vision) يكتشف الدراجات النارية في الشارع، ويحدد هل **السائق** و**الراكب** يرتديان الخوذة أم لا، ثم يحسب نسبة عدم الالتزام.

---

## 1. المشكلة

الدراجات النارية (الموتو) وسيلة نقل أساسية في كيغالي والمدن الرواندية. ورغم أن ارتداء الخوذة إجراء سلامة أساسي، فإن بعض السائقين والركاب لا يرتدونها، وهذا يرفع خطر الإصابات الخطيرة في الرأس عند الحوادث.

المراقبة اليدوية صعبة لأن:
- عدد الدراجات كبير والحركة سريعة.
- لا يمكن لأي شخص مراقبة كل الطرق طوال اليوم.
- لا توجد إحصاءات دقيقة عن نسبة الالتزام في كل منطقة.

## 2. الحل المقترح

نموذج **YOLO** لكشف الأجسام يحلل فيديو من كاميرا ثابتة ويقوم بـ:

1. اكتشاف كل دراجة نارية.
2. اكتشاف رأس السائق والراكب وتصنيفه: **بخوذة** أو **بدون خوذة**.
3. **تتبع** كل دراجة (Tracking) حتى لا تُحسب أكثر من مرة.
4. عرض إحصاءات مثل: *"من أصل 100 دراجة، 35 فيها شخص بلا خوذة"*.

### الاستخدامات
- حملات التوعية المرورية وتحديد المناطق الأكثر مخالفة.
- دعم الجهات المرورية بإحصاءات موثوقة.
- مشروع بحثي أو مشروع تخرج بقيمة محلية حقيقية.

## 3. الفئات (Classes)

| الرقم | الفئة | المعنى |
|---|---|---|
| 0 | `motorbike` | الدراجة النارية |
| 1 | `rider_helmet` | السائق بخوذة |
| 2 | `rider_no_helmet` | السائق بدون خوذة |
| 3 | `passenger_helmet` | الراكب بخوذة |
| 4 | `passenger_no_helmet` | الراكب بدون خوذة |

> الفئات الجاهزة في الداتا ست العامة تختلف قليلاً من داتا ست لأخرى، لذلك ستحتاج لتوحيد الأسماء قبل الدمج (يمكن فعل ذلك في Roboflow عبر *Modify Classes*).

---

## 4. مصادر الداتا ست وروابط التحميل

تم التحقق من وجود هذه الصفحات. **راجع الترخيص (License) في كل صفحة قبل الاستخدام**، وبعضها يتطلب حساباً مجانياً للتحميل.

### أ) Roboflow Universe (الأفضل لـ YOLO: تحمّل بصيغة YOLO مباشرة)

| الداتا ست | الوصف | الرابط |
|---|---|---|
| Motorcycle Helmet Detection Dataset (Mapua University) | حوالي 3.7 ألف صورة في النسخة v8 (تشمل التضخيم)، فئات: `rider_full_face`, `rider_half_face`, `rider_helmet_invalid`, `rider_no_helmet`، ترخيص CC BY 4.0 | https://universe.roboflow.com/mapua-university/motorcycle-helmet-detection-dataset |
| Helmet Detection (Lam Pham) | حوالي 850 صورة من الإنترنت + 150 صورة مُسمّاة يدوياً من مواقف حقيقية، ترخيص CC BY 4.0 | https://universe.roboflow.com/lam-phams-project-workspace/helmet-detection-2fyas |
| Vehicle_Helmet_Detection_PPS | حوالي 1300 صورة أصلية (2310 بعد التضخيم) | https://universe.roboflow.com/ai-pps-workspace/vehicle_helmet_detection_pps/dataset/3 |
| Helmet Detection (cs173) | 688 صورة، صغيرة وسريعة للتجربة الأولى | https://universe.roboflow.com/cs173-fzsws/helmet-detection-ftjyw/dataset/2 |
| helm detection | 1448 صورة لسائقي دراجات بدون خوذة، ترخيص CC BY 4.0 | https://universe.roboflow.com/deteksi-pengendara-motor-tanpa-menggunakan-helm-dengan-algoritma-you-only-look-onceyolov8/helm-detection-tp97q |
| Helmet Detection Project | فئات تتضمن دراجات وخوذات، ترخيص MIT | https://universe.roboflow.com/firstimagecorpus/helmet-detection-project-5vcud |
| HelmetDetection (research) | نسخة v4 بصيغ YOLO المختلفة | https://universe.roboflow.com/research-7unyz/helmetdetection-oydmy/dataset/4 |

**طريقة التحميل:** افتح الرابط ← Dataset ← اختر نسخة (Version) ← **Download Dataset** ← الصيغة **YOLOv8** (أو الأحدث) ← *download zip* أو *show download code* لاستخدامه داخل Colab.

### ب) Kaggle

| الداتا ست | الوصف | الرابط |
|---|---|---|
| Helmet Detection (andrewmvd) | حوالي 764 صورة، فئتان (بخوذة / بدون خوذة)، التسميات بصيغة PASCAL VOC فتحتاج تحويلاً إلى YOLO. راجع الصور لأن بعضها قد لا يخص الدراجات النارية | https://www.kaggle.com/datasets/andrewmvd/helmet-detection |
| HelmetViolations | 1004 صورة من زاوية علوية، فئات: `Plate`, `WithHelmet`, `WithoutHelmet`، بصيغة YOLOv9، حجمها حوالي 200 ميغابايت | صفحة التعريف: https://hyper.ai/en/datasets/36494 (ابحث عن "HelmetViolations" في Kaggle للتحميل من المصدر) |

### ج) مصادر أكاديمية

| المصدر | الوصف | الرابط |
|---|---|---|
| AI City Challenge 2023، المسار 5 | أفضل مصدر للتدريب على سائق/راكب 1/راكب 2: **100 فيديو** للتدريب بدقة 1920×1080 من كاميرات مرور في الهند، بـ 7 فئات. الوصول يتطلب تسجيلاً عبر موقع التحدي الرسمي | وصف الداتا: https://arxiv.org/pdf/2304.09248 ، وملخص التحدي: https://arxiv.org/pdf/2404.09432 |
| Mendeley Data | 32 فيديو لسائقين بخوذة وبدونها (كل سائق في فيديوين) | https://data.mendeley.com/datasets/bmy35m25pw |
| Zenodo | نسخة مقسّمة (تدريب/تحقق/اختبار) بنسبة تقارب 7:2:1 من داتا ست Kaggle أعلاه | https://zenodo.org/record/8312397 |

### د) بياناتك المحلية من كيغالي (الأهم)

الداتا العامة غالباً من الهند وجنوب شرق آسيا، وشكل الخوذات والدراجات والشوارع يختلف عن رواندا. لذلك:

- صوّر فيديوهات قصيرة من **مكان آمن** (جسر مشاة، شرفة، سيارة متوقفة) وليس من وسط الطريق.
- نوّع الظروف: نهار، مساء، مطر، ازدحام، زوايا مختلفة.
- استخرج إطاراً كل نصف ثانية تقريباً، واستهدف **300 إلى 1000 صورة**.
- سمِّ الصور باستخدام [Roboflow](https://roboflow.com) أو CVAT أو Label Studio.

---

## 5. خطة التنفيذ

### المرحلة 1: نموذج أساسي
درّب YOLO على داتا ست عامة (مثل Mapua أو Lam Pham) على Google Colab، ثم اختبره على صور من كيغالي لترى مواضع ضعفه.

### المرحلة 2: Fine-tuning ببيانات محلية
ادمج البيانات المحلية مع العامة وأعد التدريب انطلاقاً من أوزان المرحلة الأولى.

```python
# pip install ultralytics
from ultralytics import YOLO

# المرحلة 1: التدريب على الداتا العامة
model = YOLO("yolov8s.pt")   # يمكن استخدام إصدار أحدث من YOLO إن توفر
model.train(data="data.yaml", epochs=50, imgsz=960, batch=16)

# المرحلة 2: Fine-tuning على البيانات المحلية
model = YOLO("runs/detect/train/weights/best.pt")
model.train(data="rwanda_data.yaml", epochs=30, imgsz=960, lr0=0.001)
```

> الدراجات صغيرة وسريعة، لذلك يُفضّل `imgsz=960` أو أكبر ونموذج بحجم `s` أو `m` إن سمح جهازك.

### المرحلة 3: التتبع والعدّ

```python
from ultralytics import YOLO

model = YOLO("runs/detect/train2/weights/best.pt")
no_helmet_ids = set()
names = model.names

for r in model.track(source="kigali.mp4", persist=True,
                     tracker="bytetrack.yaml", stream=True):
    if r.boxes.id is None:
        continue
    for cls, tid in zip(r.boxes.cls.int().tolist(), r.boxes.id.int().tolist()):
        if "no_helmet" in names[cls]:
            no_helmet_ids.add(tid)

print("عدد الأشخاص بلا خوذة:", len(no_helmet_ids))
```

### المرحلة 4: واجهة العرض
واجهة بسيطة بـ **Streamlit** أو **Gradio**: ترفع فيديو فتظهر النتائج والإحصاءات ونسبة الالتزام.

### المرحلة 5: التقييم
استخدم مقاييس **mAP50** و**Precision** و**Recall**، وركّز على فئات `no_helmet` لأنها الأهم وغالباً الأقل عدداً في الداتا.

---

## 6. هيكل المشروع المقترح

```
helmet-rwanda/
├── data/
│   ├── public/          # الداتا العامة
│   ├── rwanda/          # صور كيغالي المسمّاة
│   └── data.yaml
├── notebooks/
│   └── train.ipynb      # Colab
├── src/
│   ├── track.py
│   └── app.py           # Streamlit
├── runs/                # نتائج التدريب
└── README.md
```

---

## 7. التحديات وكيفية معالجتها

| التحدي | الحل |
|---|---|
| عدم توازن الفئات (بدون خوذة أقل عدداً) | زيادة صور `no_helmet` المحلية، واستخدام augmentation |
| الراكب مخفي خلف السائق | فئات مستقلة للراكب، وبيانات من زوايا متنوعة |
| الإضاءة الضعيفة والمطر | صور ليلية وممطرة في بيانات التدريب |
| الدراجات الصغيرة والبعيدة | `imgsz` أكبر، وتقريب الكاميرا |
| اختلاف أنواع الخوذات | أمثلة محلية متنوعة |

## 8. الخصوصية والأخلاقيات

- لا تنشر وجوه الناس أو لوحات الأرقام علناً، واستخدم التمويه (blur) في العروض والداتا التي تشاركها.
- النظام لأغراض التوعية والإحصاء، وليس لتشويه سمعة أشخاص بعينهم.
- صوّر دائماً من مكان آمن وبعيد عن حركة السير.
- التزم بتراخيص الداتا ست (CC BY يتطلب ذكر المصدر).

## 9. أفكار للتطوير لاحقاً

- قراءة لوحات الأرقام (ANPR) بعد كشف المخالفة.
- تطبيق جوال أو كاميرا مباشرة بـ OpenCV.
- لوحة تحكم بإحصاءات حسب الساعة والمنطقة.
- تشغيل النموذج على جهاز صغير (Jetson أو Raspberry Pi) بعد تصديره إلى ONNX أو TFLite.

---

## 10. المراجع

- ultralytics (YOLO): https://docs.ultralytics.com
- Roboflow Universe: https://universe.roboflow.com
- AI City Challenge 2023 (Track 5): https://arxiv.org/pdf/2304.09248
