# 🚀 Anomaly Detection System

A Machine Learning-based web application that detects unusual patterns and outliers in datasets using the **Isolation Forest** algorithm. Built with **Python**, **Streamlit**, **Pandas**, **NumPy**, and **Scikit-Learn**.

---

## 📌 Project Overview

This application enables users to upload a CSV dataset, automatically preprocess the data, identify anomalies using machine learning, visualize abnormal records, and download the results.

The project demonstrates practical implementation of:

* Data Preprocessing
* Feature Engineering
* Unsupervised Machine Learning
* Outlier Detection
* Interactive Data Visualization
* Web Application Development with Streamlit

---

## ✨ Features

✅ Upload CSV datasets

✅ Automatic numerical feature selection

✅ Missing value handling

✅ Feature scaling using StandardScaler

✅ Isolation Forest-based anomaly detection

✅ Adjustable anomaly percentage (contamination)

✅ Interactive anomaly visualization

✅ Download processed dataset

✅ User-friendly Streamlit interface

---

## 🛠️ Tech Stack

| Technology   | Purpose              |
| ------------ | -------------------- |
| Python       | Core Programming     |
| Pandas       | Data Processing      |
| NumPy        | Numerical Operations |
| Scikit-Learn | Machine Learning     |
| Matplotlib   | Data Visualization   |
| Streamlit    | Web Application      |

---

## 🧠 Machine Learning Algorithm

### Isolation Forest

Isolation Forest is an unsupervised anomaly detection algorithm that identifies unusual observations by isolating them from the majority of data points.

### Why Isolation Forest?

* Works without labeled data
* Efficient on large datasets
* Fast training and prediction
* Specifically designed for anomaly detection
* Handles high-dimensional data effectively

---

## 📂 Project Structure

```text
ANOMALY-DETECTION-SYSTEM
│
├── app.py
├── requirements.txt
├── README.md
│
└── .streamlit
    └── config.toml
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/your-username/anomaly-detection-system.git
cd anomaly-detection-system
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
streamlit run app.py
```

---

## 🚀 How It Works

1. Upload a CSV dataset.
2. Select numerical columns.
3. Configure anomaly percentage.
4. Run Isolation Forest.
5. View detected anomalies.
6. Visualize results.
7. Download processed dataset.

---

## 📊 Sample Output

| Record       | Status  |
| ------------ | ------- |
| Normal Data  | Normal  |
| Outlier Data | Anomaly |

---

## 🔮 Future Enhancements

* Excel file support
* Multiple anomaly detection algorithms
* Correlation heatmap
* Real-time anomaly monitoring
* Model comparison dashboard
* Cloud deployment

## 👨‍💻 Author

**Arnav**

B.Tech Computer Science and Engineering

SRM Institute of Science and Technology, Ramapuram

---

## ⭐ If you found this project useful, consider giving it a star.
