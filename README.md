# 🌿 Plant Disease Prediction System

An end-to-end AI-powered Plant Disease Prediction System that detects diseases in crop leaves using Deep Learning (TensorFlow/Keras). The project includes a trained CNN model, a React.js web application, a React Native mobile application, and deployment on Google Cloud Platform.

---

## 🚀 Features

- 🌱 Detect plant diseases from leaf images
- 🤖 Deep Learning model built with TensorFlow/Keras
- 📱 React Native mobile application
- 💻 React.js web application
- ☁️ Deployed on Google Cloud Platform
- ⚡ Fast image prediction
- 📊 Training history visualization
- 🔍 Support for multiple plant species and diseases

---

# Tech Stack

### Artificial Intelligence

- Python
- TensorFlow
- Keras
- NumPy
- OpenCV
- Scikit-learn
- Matplotlib
- Pandas

### Frontend

- React.js
- React Native

### Backend

- Flask / FastAPI *(Update according to your project)*

### Cloud

- Google Cloud Platform

---

# Dataset

This project uses the **PlantVillage Dataset**, one of the most widely used datasets for plant disease classification.

### Dataset Information

- Multiple plant species
- Healthy and diseased leaf images
- Thousands of labeled images
- RGB image dataset
- Used for CNN-based image classification

> **Note:** The dataset is not included in this repository because of its large size.

---

# Data Preparation

The following preprocessing steps were applied before training the model:

- Removed corrupted images
- Organized images by class labels
- Resized all images to the required input size
- Normalized pixel values
- Encoded class labels
- Split dataset into:
  - Training Set
  - Validation Set
  - Testing Set
- Applied data augmentation to improve model generalization

---

# Model Architecture

The CNN model includes:

- Convolution Layers
- ReLU Activation
- Max Pooling
- Batch Normalization
- Dropout
- Flatten Layer
- Dense Layers
- Softmax Output Layer

---

# Model Training

The model was trained using:

- Loss Function: Categorical Crossentropy
- Optimizer: Adam
- Metric: Accuracy
- Early Stopping
- Model Checkpoint

---

# Project Structure

```
Plant-Disease-Prediction/
│
├── model/
├── frontend/
├── mobile/
├── PlantVillage/
├── plant_village_Project.ipynb
├── my_model.keras
├── data_scaler.pkl
├── training_history.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Installation

Clone the repository

```bash
git clone https://github.com/your-username/Plant-Disease-Prediction.git
```

Move into the project

```bash
cd Plant-Disease-Prediction
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

---

# Model Performance

| Metric | Value |
|---------|---------|
| Training Accuracy | XX% |
| Validation Accuracy | XX% |
| Test Accuracy | XX% |

*(Replace with your actual results.)*

---

# Future Improvements

- More plant species support
- Real-time camera prediction
- Explainable AI (Grad-CAM)
- Disease severity estimation
- Fertilizer recommendations
- Multi-language support

---

# Deployment

The application has been deployed using:

- Google Cloud Platform
- React.js Web Application
- React Native Mobile Application

---

# Author

**Hashir Ahmad**

AI Engineer | Deep Learning Engineer | MERN Stack Developer

LinkedIn: https://linkedin.com/in/your-profile

GitHub: https://github.com/your-username

---

# License

This project is licensed under the MIT License.
