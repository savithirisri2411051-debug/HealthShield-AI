# 🩺 HealthShield AI

## 📌 Project Description

HealthShield AI is an AI-powered early disease detection system developed using Python, Machine Learning, and Streamlit.

The system helps users predict the possibility of common health conditions based on the health information provided by the user. It provides a simple and interactive web interface for disease prediction.

The project focuses on three major health conditions:

- ❤️ Heart Disease
- 🩸 Diabetes
- 🫘 Kidney Disease

It also includes a 🎤 Voice Assistant to make the system easier to interact with.

---

## ✨ Features

- ❤️ Heart Disease Prediction
- 🩸 Diabetes Prediction
- 🫘 Kidney Disease Prediction
- 🤖 Machine Learning-based prediction
- 📊 Interactive prediction results
- 🎤 Voice Assistant
- 🖥️ User-friendly Streamlit interface
- 📁 Pre-trained Machine Learning models
- 📈 Data processing and visualization
- ⚡ Fast local prediction
- 🔒 Local processing of user inputs

---

## 🔄 System Workflow / Architecture

```text
                    🩺 HealthShield AI
                           │
                           ▼
                    👤 User Input
                           │
             ┌─────────────┼─────────────┐
             ▼             ▼             ▼
       ❤️ Heart       🩸 Diabetes     🫘 Kidney
        Input           Input          Input
             │             │             │
             ▼             ▼             ▼
        🤖 ML Model    🤖 ML Model    🤖 ML Model
             │             │             │
             └─────────────┼─────────────┘
                           ▼
                    📊 Prediction
                           │
                  ┌────────┴────────┐
                  ▼                 ▼
             🖥️ Result          🎤 Voice
              Display           Assistant
```

---

## 🤖 Machine Learning

HealthShield AI uses Machine Learning classification models to predict possible health conditions.

### ❤️ Heart Disease

The system takes relevant patient health parameters as input and uses a trained Machine Learning model to predict the possibility of heart disease.

### 🩸 Diabetes

The system uses patient health parameters and a trained Machine Learning model to predict the possibility of diabetes.

### 🫘 Kidney Disease

The system uses relevant medical parameters and a trained Machine Learning model to predict the possibility of kidney disease.

The trained models are stored inside the `models/` directory.

---

## 🛠️ Technologies Used

- Python
- Streamlit
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Machine Learning
- Speech Recognition
- PyAudio
- Visual Studio Code
- Git
- GitHub

---

## 📂 Project Structure

```text
HealthShield-AI/
│
├── 📁 data/
│   ├── diabetes.csv
│   ├── heart.csv
│   └── kidney_disease.csv
│
├── 📁 models/
│   ├── diabetes.pkl
│   ├── heart.pkl
│   └── kidney.pkl
│
├── 📄 app.py
├── 📄 train_model.py
├── 📄 utils.py
├── 📄 voice_assistant.py
├── 🔊 voice.wav
├── 📄 requirements.txt
├── 📄 .gitignore
└── 📄 README.md
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/savithirisri2411051-debug/HealthShield-AI.git
```

### 2. Open the Project Folder

```bash
cd HealthShield-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows:

```powershell
.venv\Scripts\activate
```

### 5. Install Required Libraries

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

Run the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser.

```text
http://localhost:8501
```

---

## 📊 Disease Prediction

HealthShield AI provides prediction for three health conditions:

| Disease | Input | Prediction |
|---|---|---|
| ❤️ Heart Disease | Health parameters | Heart disease risk |
| 🩸 Diabetes | Health parameters | Diabetes risk |
| 🫘 Kidney Disease | Medical parameters | Kidney disease risk |

### Prediction Process

```text
User enters health information
             ↓
     Data preprocessing
             ↓
      Trained ML model
             ↓
       Model prediction
             ↓
      Result displayed
```

The prediction is intended for educational and early-awareness purposes and should not replace professional medical diagnosis.

---

## 🎤 Voice Assistant

HealthShield AI includes a Voice Assistant to improve user interaction.

The voice assistant supports voice-based input and audio responses.

### Voice Assistant Workflow

```text
🎤 User Voice
      ↓
🎧 Speech Recognition
      ↓
🤖 Processing
      ↓
📊 Health Prediction / Response
      ↓
🔊 Audio Response
```

---

## 📈 Data and Models

The project contains datasets for:

- ❤️ Heart Disease
- 🩸 Diabetes
- 🫘 Kidney Disease

The datasets are used for training and testing the Machine Learning models.

The trained models are saved as `.pkl` files inside the `models` directory.

---

## 🔒 Privacy

HealthShield AI is designed to perform prediction locally.

User-provided health information is processed by the local application and is not intentionally sent to a cloud server by the application itself.

Users should still avoid entering unnecessary personal or sensitive information.

---

## ⚠️ Disclaimer

HealthShield AI is an educational Machine Learning project.

The predictions generated by this application are intended only for educational and early-awareness purposes.

The system should not be used as a substitute for professional medical advice, diagnosis, or treatment.

Always consult a qualified healthcare professional for medical decisions.

---

## 🚀 Future Enhancements

- 📱 Mobile application
- 🌐 Online deployment
- 🌍 Multi-language support
- 🧠 Improved Machine Learning models
- 📊 Advanced health analytics
- 🎤 Improved voice interaction
- 🔐 Enhanced security
- 📈 Patient history and visualization
- ☁️ Cloud deployment

---

## 👩‍💻 Author

### Savithiri Sri B

**Department:** Artificial Intelligence and Data Science

**Project:** HealthShield AI

**GitHub:**  
https://github.com/savithirisri2411051-debug/HealthShield-AI

---

## ⭐ Project

If you find this project useful, consider giving the repository a ⭐ star.

---

### 🩺 HealthShield AI

**AI-powered early disease detection using Machine Learning and Streamlit.**
