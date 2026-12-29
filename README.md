<p align="center">
  <a href="https://hisanaai.com/"><img src="media/hisana.jpg" alt="HISANA AI | حصانة" width="260"></a>
</p>

<h1 align="center">HISANA AI · حصانة</h1>

<p align="center" dir="rtl">
  منصة تشرح مؤشرات الاحتيال في الرسائل العربية وتقترح الخطوة التالية حسب تفاعل المستخدم مع الرسالة.<br>
  <strong>مشروع جماعي ضمن هاكاثون نمكّن للذكاء الاصطناعي 2026</strong>
</p>

<p align="center">
  <a href="https://hisanaai.com/"><strong>جرّب المنصة · Live app</strong></a> &nbsp; · &nbsp;
  <a href="media/hisana.mp4?raw=true"><strong>الفيديو · 30s demo</strong></a> &nbsp; · &nbsp;
  <a href="analyze.py"><strong>تحليل البيانات · Python</strong></a>
</p>

<p align="center">
  <strong>Yasser Alsehli · ياسر السهلي</strong><br>
  Data Analysis &amp; Engineering · Machine Learning<br>
  <code>Python</code> <code>SQLite</code> <code>TF-IDF</code> <code>Logistic Regression</code>
</p>

## What if there’s no link? | كيف نكتشف الاحتيال في رسالة بلا رابط؟

<div dir="rtl">

في عيّنتنا، **ثلاث من كل أربع رسائل مصنّفة احتيالية كانت بلا رابط**. لذلك درستُ صياغة الرسائل وطريقة استدراج المتلقي. ظهر طلب الانتقال إلى قناة تواصل خاصة في 18 من 32 رسالة مصنّفة احتيالية، مقابل 14 من 270 رسالة سليمة.

</div>

HISANA explains why an Arabic message looks suspicious and suggests what to do next. In our sample, **75% of scam-labeled messages had no URL**. I examined language cues alongside domain checks and evaluated how often the engine flagged legitimate messages.

![Of 32 scam-labeled messages, 24 had no URL. The engine flagged 22 of 24 without links and 7 of 8 with links.](media/validation.svg)

<details open>
<summary><strong>العربية · مساهمات الفريق وقراءة النتائج</strong></summary>

<div dir="rtl">

### من الرسالة إلى القرار

في الفيديو، تصل رسالة عن شحنة متوقفة لشخص ينتظر شحنة فعلًا. يوضّح حصانة كيف تضغط المهلة القصيرة على المتلقي، ويعرض أسباب الاشتباه في الرابط. يفتح المستخدم تطبيق الشحن الرسمي ليتحقق من حالة الشحنة. وإذا سبق له التفاعل مع الرسالة، تقدّم ميزة «الإنقاذ الذكي» خطوات تناسب ما حدث.

### مساهمات الفريق

#### دوري في البيانات والذكاء الاصطناعي

- تولّيت مسؤولية جمع بيانات المشروع بالتعاون مع زميلتَيّ، وأسهمنا معًا في بناء مجموعة البيانات المستخدمة في تطوير النموذج.
- نظّفت البيانات وأخفيت المعلومات الشخصية وعطّلت الروابط ووثّقت أساس تصنيف كل رسالة.
- بنيت قاعدة معرفة باستخدام SQLite تضم 56 نطاقًا رسميًا موثقًا لـ46 جهة، وحلّلت أنماط الخداع والمؤشرات المشتركة بين الرسائل السليمة والاحتيالية.
- طوّرت محركًا يجمع بين قواعد قابلة للتفسير ونموذج انحدار لوجستي يعتمد على تمثيل مقاطع الحروف باستخدام TF-IDF.
- حلّلت الحالات التي فاتت المحرك والإنذارات الخاطئة، ووثّقت حدود النتائج قبل عرضها.

#### تطوير المنصة وتجربة المستخدم

- **الواجهة الخلفية والتكامل** — تولّت إحدى زميلتَيّ تطوير واجهات برمجة التطبيقات باستخدام FastAPI، وربط محرك التحليل وقاعدة البيانات بالمنصة، وتجهيز الخدمة للنشر.
- **تجربة المستخدم والواجهة الأمامية** — تولّت زميلتي الأخرى تصميم رحلة المستخدم في Figma وتطوير واجهات الفحص والنتائج والإنقاذ الذكي. وتعاونّا جميعًا في تحسين تجربة الاستخدام وطريقة عرض النتائج.

#### فكرة الفيديو وتنفيذه

اقترحتُ فكرة السيناريو وطريقة عرضه بصريًا. يبدأ [الفيديو](media/hisana.mp4?raw=true) بلقطة واسعة لحيّ تظهر فيه العمائر والبيوت، ثم يصل إشعار إلى أحد المنازل وننتقل إلى شخص ينتظر شحنة. تولّت زميلتاي معًا تنفيذ الفكرة وإنتاج الفيديو.

### قراءة النتائج

شملت بيانات التطوير 338 رسالة، منها 302 حقيقية و36 اصطناعية. تقتصر النتائج أدناه على الرسائل الحقيقية. صنّف الفريق 270 رسالة سليمة و32 احتيالية، منها 3 مؤكدة و29 مرجّحة. أبقينا الرسائل من القالب أو العائلة نفسها معًا عند تقسيم البيانات. احتسبنا الحكمين «مشبوهة» و«احتيال مرجّح» تنبيهًا.

في التقسيم المرجعي (Seed 42)، اكتشف المحرك **22 من 24** رسالة مصنّفة احتيالية بلا رابط، و**7 من 8** تحتوي على رابط. من أصل 53 تنبيهًا، وافق 29 تنبيهًا تصنيف الاحتيال وأخطأ المحرك في 24 رسالة سليمة. لذلك تمثّل التنبيهات دعوة للتحقق، وقد تخطئ في الاتجاهين.

</div>
</details>

<details>
<summary><strong>English · Team contributions and findings</strong></summary>

### A delivery message that feels plausible

The video follows someone expecting a parcel who receives a message about a delivery hold. HISANA highlights pressure tactics and explains how to verify the delivery. Its recovery flow tailors next steps to what the user has already done.

In our sample, **24 of 32 real messages labeled as scams had no URL**. We examined the wording alongside the domain. A request to move to a private channel appeared in 18 of the 32 scam-labeled messages and 14 of the 270 legitimate ones. The overlap illustrates why a single cue can be misleading.

### Team contributions

#### My role in data and AI

I led data collection in collaboration with my two teammates. Together, we built the dataset used to develop the model. I cleaned and labeled messages, masked personal details, disabled links and documented the evidence behind each label. I analyzed patterns across legitimate and scam-labeled messages and built a SQLite knowledge base covering 56 verified domains across 46 organizations. I developed and evaluated a detection engine that combines interpretable rules with logistic regression over character-level TF-IDF features. I investigated missed scams and false alarms and documented the limits of the results.

#### Platform development and user experience

- **Backend and integration** — One teammate built the FastAPI endpoints, connected the analysis engine and database to the platform, and prepared the service for deployment.
- **User experience and frontend** — Another teammate designed the user journey in Figma and built the scan, results and recovery screens. We all helped refine the experience and how the interface presents results.

#### Video concept and production

I proposed the story and visual approach for the [demo video](media/hisana.mp4?raw=true). It opens with a wide shot of a neighborhood of apartment buildings and houses. A notification draws us into one home, where someone is expecting a parcel. My two teammates brought the concept to life and produced the video together.

### What the results mean

Development used 338 messages. The figures below exclude 36 synthetic examples. The 302 real messages included 270 labeled legitimate and 32 labeled as scams, of which 3 were confirmed and 29 probable. We kept related templates and message families in the same fold. Both suspicious and likely-scam verdicts counted as alerts.

In the reference split, the engine flagged 22 of 24 scam-labeled messages without links and 7 of 8 with links. Of 53 alerts, 29 matched scam labels and 24 were false alarms.

</details>

## V1.1.1 · Internal validation | التحقق الداخلي

302 real messages · 270 legitimate · 32 labeled as scams (3 confirmed, 29 probable)

> النتائج تقديرات داخلية على بيانات التطوير. قد يؤدي اختيار العتبات من البيانات نفسها إلى تقديرات متفائلة.
>
> Thresholds were selected on the same development data. Performance on independent messages remains unmeasured.

| Metric · المقياس | Seed 42 | Mean of 3 seeds · متوسط 3 تقسيمات |
| --- | ---: | ---: |
| Accuracy · نسبة التصنيفات الصحيحة | 91.1% | 90.3% |
| Recall · نسبة اكتشاف الاحتيال | 90.6% | 88.5% |
| Precision · نسبة التنبيهات الصحيحة | 54.7% | 52.5% |
| F1 · التوازن بين الاكتشاف وصحة التنبيهات | 68.2% | 65.9% |
| False positive rate · نسبة الإنذار الخاطئ بين الرسائل السليمة | 8.9% | 9.5% |

## التحديات وفرص التحسين | Challenges and next steps

<div dir="rtl">

**التحدي الأبرز هو تقليل الإنذارات الخاطئة مع الحفاظ على قدرة المحرك على اكتشاف الاحتيال.** في التقسيم المرجعي (Seed 42)، رصد المحرك 29 من أصل 32 رسالة مصنّفة احتيالية (90.6%). لكنه أطلق أيضًا 24 تنبيهًا على رسائل سليمة، فكانت **29 من أصل 53 تنبيهًا صحيحة (54.7%)**.

تضم العيّنة 270 رسالة سليمة مقابل 32 رسالة مصنّفة احتيالية. لذلك، رغم أن 8.9% فقط من الرسائل السليمة أثارت تنبيهًا، شكّلت هذه الرسائل 45.3% من جميع التنبيهات.

**خطوات التحسين المقترحة**

1. مراجعة الرسائل السليمة الـ24 التي أثارت تنبيهات، وتحسين طريقة تحليل سياق العبارات المشتركة بين الرسائل السليمة والاحتيالية.
2. مقارنة عتبات التصنيف على بيانات التطوير، وقياس عدد الإنذارات الخاطئة التي نتجنبها وعدد الرسائل الاحتيالية التي قد يفوتها المحرك عند كل عتبة.
3. توسيع العيّنة برسائل حقيقية أكثر تنوعًا، وتخصيص مجموعة مستقلة للتقييم النهائي بعد تثبيت النموذج والعتبة.

</div>

<details>
<summary><strong>English · Challenges and next steps</strong></summary>

**The main challenge is reducing false alarms while preserving recall.** In the reference split (seed 42), the engine flagged 29 of 32 scam-labeled messages (90.6% recall). It also flagged 24 legitimate messages, so **29 of 53 alerts were correct (54.7% precision)**.

The sample contained 270 legitimate messages and 32 labeled as scams. With this class imbalance, a false positive rate of 8.9% among legitimate messages meant that 45.3% of all alerts were false alarms.

**Proposed improvements**

1. Review the 24 false alarms and refine how the model interprets phrases common to both classes in context.
2. Compare thresholds on development data, counting false alarms avoided and scams missed at each setting.
3. Collect more diverse real messages and reserve an independent set for final evaluation once the model and threshold are fixed.

</details>

## Reproduce the analysis | إعادة حساب النتائج

```bash
python3 analyze.py
python3 -m unittest discover -s tests
```

<div dir="rtl">

يعيد السكربت حساب المقاييس ومقارنة انتشار المؤشرات ورسم الشكل أعلاه من أعداد مجمّعة فقط. يحتاج إلى بايثون 3.8 أو أحدث. تبقى الرسائل الأصلية وقاعدة البيانات وملفات تدريب النموذج خارج هذا المستودع حفاظًا على الخصوصية.

</div>

The script uses Python 3.8+ and its standard library to recompute metrics, compare indicator prevalence and regenerate the chart. This portfolio analysis uses aggregate counts only. It does not retrain the model or reproduce the platform.

- [Validation counts](data/validation.csv) — each row uses the same 302 messages with a different split. TP and FN refer to flagged and missed scam labels. FP and TN refer to flagged and unflagged legitimate messages. The last two fields describe the subgroup without links.
- [Indicator counts](data/indicators.csv) — each row counts messages containing one indicator. Indicators can overlap. The gap is the scam-group percentage minus the legitimate-group percentage, in percentage points.

Source · HISANA team, December 2026. Aggregate counts from `v111_internal_validation.json` and `indicator_prevalence.csv`. The team produced the video and built the live platform.
