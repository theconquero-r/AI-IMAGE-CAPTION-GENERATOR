# 🧠 AI Image Caption Generator

An advanced AI-powered image caption generator that combines **object detection + vision-language models** to produce more accurate and context-aware captions while reducing hallucinations.

---

## 🔍 Overview

This project integrates multiple AI components:

- **GroundingDINO** → Open-vocabulary object detection  
- **LLaVA (via Ollama)** → Multimodal caption generation  
- **Streamlit** → Interactive UI  
- **Ollama** → Local LLM execution  

👉 Unlike traditional caption models, this system **guides caption generation using detected objects**, improving accuracy and reducing hallucination.

---

## ✨ Features

- 📸 Upload an image and generate captions  
- 🎯 Object detection to guide captioning  
- 🧠 Reduced hallucination vs standalone LLaVA  
- 💻 Fully local inference (no APIs required)  
- 🌐 Simple Streamlit UI  

---

## ⚙️ Core Pipeline

Image Upload
│
▼
GroundingDINO Object Detection
│
▼
Detected Objects (labels)
│
▼
Prompt Injection into LLaVA
│
▼
Final Caption (Context-Aware)


---

## 🧪 Experimental Pipeline (Optional)

Image
↓
Initial LLaVA Caption
↓
Noun Extraction (NLP)
↓
GroundingDINO Verification
↓
Refined Caption


---

## 📁 Project Structure

Ai_Caption_generator
│
├── app.py
├── llava_caption.py
├── grounding_dino_detector.py
├── requirements.txt
│
├── GroundingDINO/
│
├── models/
│ └── groundingdino_swint_ogc.pth
│
├── uploads/
│
└── logo.jpeg


---

## ⚡ Installation

---

## ⚡ Installation

### 1️⃣ Clone Repository

```bash
git clone <your-repo-link>
cd Ai_Caption_generator
2️⃣ Install Dependencies
pip install -r requirements.txt
3️⃣ Install Ollama + Model

Install Ollama from: https://ollama.com

ollama pull llava
▶️ Running the App
streamlit run app.py

Open in browser:

http://localhost:8501
🧾 Example

Input Image:
Dog sitting on grass

Detected Objects:

dog
grass

Generated Caption:

A dog sitting on the grass in a park.

🧰 Technologies Used
Component	Purpose
GroundingDINO	Object Detection
LLaVA	Caption Generation
Ollama	Local Inference Engine
Streamlit	Web UI
⚠️ Current Limitations
Detection depends on prompt vocabulary
Small objects may be missed
LLaVA may still hallucinate slightly
CPU inference can be slow
🚀 Future Improvements
1. Region-based Captioning

Caption each detected bounding box separately

2. CLIP Integration

Auto-generate object labels dynamically

3. SAM Integration

Segment objects before captioning

4. Multi-caption Ranking

Generate multiple captions and rank best

5. GPU Acceleration

Enable CUDA for faster inference

6. NLP-based Filtering

Better noun extraction instead of regex

7. Visual Bounding Boxes

Display detections on image

🔮 Vision

This project can evolve into a research-level vision-language pipeline:

GroundingDINO
   +
Segment Anything (SAM)
   +
CLIP
   +
LLaVA
🎯 Capabilities
Scene understanding
Object-level reasoning
High-accuracy captioning
Reduced hallucination
👨‍💻 Author

Built as part of an AI learning + system design journey 🚀


---

# ✅ 🔧 UPDATED requirements.txt (Clean + Correct)

```txt
# UI
streamlit==1.36.0

# LLM runtime
ollama==0.3.0

# Core libs
pillow==10.4.0
numpy==1.26.4
opencv-python==4.10.0.84

# PyTorch
torch==2.3.1
torchvision==0.18.1

# Transformers ecosystem
transformers==4.41.2
accelerate==0.30.1
tokenizers==0.19.1
huggingface-hub==0.23.4

# GroundingDINO dependencies
tqdm==4.66.4
matplotlib==3.9.0
scipy==1.13.1
pyyaml==6.0.1
einops==0.8.0
pycocotools==2.0.7

# ML utils
scikit-learn==1.5.0

# Networking
requests==2.32.3
packaging==24.1