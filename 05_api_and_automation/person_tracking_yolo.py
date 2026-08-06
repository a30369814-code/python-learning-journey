import cv2
from ultralytics import YOLO

# تحميل نموذج YOLO المدرب (سيتم تحميله تلقائياً عند التشغيل لأول مرة)
model = YOLO('yolov8n.pt')

# فتح كاميرا الـ Webcam الافتراضية (رقم 0)
cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("تعذر الوصول إلى الكاميرا.")
        break

    # استخدام نموذج YOLO لتتبع الأشخاص (class=0 يمثل الشخص في نموذج COCO)
    # persist=True تحافظ على الـ ID الخاص بالشخص عبر الإطارات المتتالية
    results = model.track(frame, persist=True, classes=[0])

    # رسم النتائج على الإطار
    annotated_frame = results[0].plot()

    # عرض الفيديو الناتج
    cv2.imshow("Person Tracking", annotated_frame)

    # الضغط على زر 'q' للخروج من البرنامج
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# إغلاق الكاميرا والنوافذ
cap.release()
cv2.destroyAllWindows()
