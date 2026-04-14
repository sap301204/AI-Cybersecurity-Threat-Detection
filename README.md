# 🛡️ AI Cybersecurity Threat Detection Dashboard

A machine learning-powered dashboard that analyzes network traffic data and detects potential cyber threats in real-time.

---

## 🚀 Features

- 🔍 Detects malicious vs normal traffic
- 📊 Interactive Streamlit dashboard
- 📈 Confidence scoring system
- ⚠️ Severity classification (Low / Medium / High / Critical)
- 📉 Threat trend visualization
- 🎯 Top risk flow identification

---

## 🧠 Model Details

- Algorithm: **ExtraTreesClassifier**
- Dataset: **UNSW-NB15**
- Accuracy: ~98%
- Features: 45 network attributes

---

## 📊 Dashboard

- Upload CSV file
- Run threat scan
- View:
  - Data preview
  - Threat counts
  - Severity distribution
  - Confidence trends
  - Alerts table

---

## ⚙️ Tech Stack

- Python
- Streamlit
- Pandas & NumPy
- Scikit-learn
- Plotly

---

## ▶️ Run Locally

```bash
git clone https://github.com/your-username/AI-Cybersecurity-Threat-Detection.git
cd AI-Cybersecurity-Threat-Detection

pip install -r requirements.txt

streamlit run dashboard/app.py
