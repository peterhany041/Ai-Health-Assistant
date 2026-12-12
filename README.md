# 🩺 AI Health Assistant  
### Intelligent Multi-Disease Risk Prediction System Powered by Artificial Intelligence

![AI Health Assistant](https://img.shields.io/badge/AI-Health%20Assistant-0077B6)
![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Medical%20AI-green)

---

## 📌 Overview

**AI Health Assistant** is an intelligent healthcare support system that predicts the risk of multiple diseases using Machine Learning models.

The system analyzes user health information and provides:

- 🩺 Disease risk prediction
- 📊 Risk probability visualization
- 🤖 AI-generated health explanations
- 🌍 Arabic & English support
- 📄 Personalized health summaries

> ⚠️ This system is designed for risk assessment and awareness purposes only. It does not replace professional medical diagnosis.

---

# ✨ Features

## 🧬 Multi-Disease Prediction

The application supports risk assessment for:

- ❤️ Heart Disease
- 🩸 Diabetes
- 🧠 Stroke
- 🫘 Chronic Kidney Disease
- 🎗 Breast Cancer


---

## 🤖 Machine Learning Models

Different Machine Learning algorithms were trained and evaluated for each disease:

- Logistic Regression
- Random Forest
- XGBoost
- SVM
- KNN
- Ensemble Models

The best-performing models were selected and saved for deployment.

---

# 🧠 AI Health Summary

After prediction, the system generates a simple explanation containing:

### 1. Result Explanation
Explains what the prediction means.

### 2. Possible Contributing Factors
Highlights important health measurements related to the result.

### 3. Healthy Recommendations
Provides general lifestyle recommendations.

The generated summary is:

- Easy to understand
- Supportive
- Available in English and Arabic

---

# 🌍 Language Support

The application supports:

✅ English  
✅ Arabic  

Translation is implemented using:

- Deep Translator
- Google Translator Service

---

# 📊 Risk Visualization

The system converts prediction probability into an understandable risk level:

🟢 Low Risk  
🟡 Moderate Risk  
🔴 High Risk  


Interactive risk gauges are created using:

- Plotly
- Streamlit Visualization Components

---

# 🖥️ Application Interface

The application provides:

- Medical themed UI
- Organized disease assessment pages
- Interactive input forms
- Health summary dashboard
- Prediction result cards


---

# 🛠️ Technologies Used

## Programming Language

- Python


## Machine Learning

- Scikit-learn
- XGBoost
- CatBoost
- Imbalanced-learn


## Data Processing

- Pandas
- NumPy


## Visualization

- Plotly
- Matplotlib


## Deployment

- Streamlit


## AI Integration

- LLM API
- AI-generated health summaries


## Translation

- Deep Translator


---

# 📂 Project Structure


## Configure AI health summaries

Personalized summaries use OpenRouter. Set `OPENROUTER_API_KEY` in the app's environment before launching it. For Streamlit Community Cloud, add the key under **App settings → Secrets**:

```toml
OPENROUTER_API_KEY = "your-openrouter-api-key"
```

Never commit a real API key to the repository. If the key is missing or the OpenRouter request fails, the app tries its optional local model and then displays a generic fallback. The local model requires `transformers` and `torch`; failures from both providers are written to the app logs.
