# 🎓 Final Year Project - ML Dashboard

An intelligent machine learning dashboard built with Streamlit for my Final Year Project.

## 📌 Features
- 📊 Data Exploration — Upload and explore your CSV data
- 🤖 Model Training — Train a RandomForest ML model with your data
- 🔮 Predictions — Upload new data and get instant predictions
- 📥 Download predictions as CSV

## 📁 Project Structure
```
streamlit-ml-app/
│
├── app.py                          # Main application file
├── requirements.txt                # Dependencies
├── README.md
│
├── pages/
│   ├── 1_Data_Exploration.py       # Data exploration page
│   ├── 2_Model_Training.py         # Model training page
│   └── 3_Predictions.py           # Predictions page
│
├── components/
│   └── charts.py                   # Reusable chart components
│
├── utils/
│   └── preprocessing.py            # Data preprocessing utilities
│
├── models/                         # Saved ML models
├── data/
│   └── sample.csv                  # Sample dataset
│
└── .streamlit/
    └── config.toml                 # Streamlit configuration
```

## 🛠️ How to Run

### 1. Clone the repository
```bash
git clone https://github.com/manduleelaknara/streamlit-ml-app.git
cd streamlit-ml-app
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the app
```bash
streamlit run app.py
```

## 🧠 Tech Stack
- Python
- Streamlit
- Scikit-learn (RandomForest Classifier)
- Pandas

## 👩‍💻 Author
**Mandulee Laknara**
Final Year Project — Intelligent System Application