# SOURCE ATTRIBUTION: Adapted from Week 4 script "04_run_classifier_in_streamlit_app_webcam.py". Modified to load the fine-tuned VGG11 model for Pareidolia emotion recognition.

import streamlit as st
from PIL import Image
import torch
from torchvision.transforms.v2 import CenterCrop


from torchvision.transforms.v2 import (
    Compose,
    ToImage,
    ToDtype,
    Resize,
    Normalize,
    Grayscale,
)

# -------------------------------
# Configuration (MATCH TRAINING)
# -------------------------------


MODEL_PATH = "model_final.pt"
IMAGE_RESOLUTION = 224 
COLOUR_CHANNELS = 3  

CLASS_NAMES = [
    'desire', 'fear', 'happy', 'hate', 'love', 'mad', 'sad'
]

# -------------------------------
# Device
# -------------------------------

device = "cpu"
if torch.cuda.is_available():
    device = "cuda"
elif torch.backends.mps.is_available():
    device = "mps"

# -------------------------------
# Model
# -------------------------------

import torchvision
from torch import nn

model = torchvision.models.vgg11(weights=None)
model.classifier[3] = nn.Linear(model.classifier[3].in_features, 256)
model.classifier[6] = nn.Linear(256, len(CLASS_NAMES))

model.load_state_dict(torch.load(MODEL_PATH, map_location=device))

model.to(device)
model.eval()

# -------------------------------
# Image preprocessing
# -------------------------------

transform = Compose([
    ToImage(),
    ToDtype(torch.float32, scale=True),
    Resize(IMAGE_RESOLUTION),
    CenterCrop(IMAGE_RESOLUTION),
    Normalize((0.5, 0.5, 0.5), (0.5, 0.5, 0.5)),
    Grayscale() if COLOUR_CHANNELS == 1 else torch.nn.Identity(),
])

# -------------------------------
# Streamlit UI
# -------------------------------

st.title("Pareidolia Emotion Classifier")
st.write(
    "Is it happy or angry? Upload a photo or use your webcam to detect perceived emotions in inanimate objects."
)

tab1, tab2 = st.tabs(["Use Webcam", "Upload Image"])

image_source = None

with tab1:
    camera_image = st.camera_input("Take a picture")
    if camera_image is not None:
        image_source = camera_image

with tab2:
    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
    if uploaded_file is not None:
        image_source = uploaded_file

if image_source is not None:

    image = Image.open(image_source).convert("RGB")
    st.image(image, caption="Your Object", use_container_width=True)

    input_tensor = transform(image)
    input_tensor = input_tensor.unsqueeze(0).to(device)

    with torch.inference_mode():
        outputs = model(input_tensor)
        probabilities = torch.softmax(outputs[0], dim=0)

    pred_index = torch.argmax(probabilities).item()
    pred_class = CLASS_NAMES[pred_index]

    st.subheader(f"Prediction: **{pred_class}**")

    st.subheader("Class probabilities")
    for class_name, prob in zip(CLASS_NAMES, probabilities):
        st.write(f"- **{class_name}**: {prob.item():.3f}")