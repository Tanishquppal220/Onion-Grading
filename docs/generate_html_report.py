import base64
import os

DOCS_DIR = "/home/tanishq/Projects/Onion_grading_new/docs"
FIG_DIR = os.path.join(DOCS_DIR, "figures")

def get_base64_img(filename):
    path = os.path.join(FIG_DIR, filename)
    ext = filename.split('.')[-1].lower()
    mime = "image/jpeg" if ext in ["jpg", "jpeg"] else "image/png"
    if os.path.exists(path):
        with open(path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode("utf-8")
            return f"data:{mime};base64,{encoded}"
    return ""

lpu_logo_b64 = get_base64_img("lpu_logo.png")
comparison_b64 = get_base64_img("comparison_old_vs_new.jpg")
pipeline_b64 = get_base64_img("pipeline-architecture.png")
cm_seg_b64 = get_base64_img("yolov8_seg_onion_confusion_matrix_normalized.png")
cm_cls_b64 = get_base64_img("defect_classifier_4class_confusion_matrix_normalized.png")

print(f"Loaded assets. Pipeline b64 length: {len(pipeline_b64)}")
