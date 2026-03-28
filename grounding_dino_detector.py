import torch
from groundingdino.util.inference import load_model, load_image, predict

CONFIG_PATH = "GroundingDINO/groundingdino/config/GroundingDINO_SwinT_OGC.py"
WEIGHTS_PATH = "models/groundingdino_swint_ogc.pth"

device = "cpu"

model = load_model(CONFIG_PATH, WEIGHTS_PATH)
model = model.to(device)

def detect_objects(image_path):

    image_source, image = load_image(image_path)

    TEXT_PROMPT = "person . animal . furniture . vehicle . electronics . food . toy . other"

    boxes, logits, phrases = predict(
        model=model,
        image=image,
        caption=TEXT_PROMPT,
        box_threshold=0.35,
        text_threshold=0.25,
        device=device
    )

    objects = []

    for p in phrases:
        parts = p.split()
        for obj in parts:
            objects.append(obj)

    objects = list(set(objects))

    return objects
