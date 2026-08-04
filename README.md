# 🚀 Predictive Maintenance System

A Machine Learning-based web application that predicts whether a machine is likely to fail based on sensor data. The application is built using **Python**, **Flask**, **Scikit-learn**, and **HTML/CSS**.

---

## 📌 Project Overview

Predictive maintenance helps industries detect machine failures before they happen. This project uses a trained Machine Learning model to analyze machine sensor values and predict whether the machine is operating normally or is likely to fail.

---

## ✨ Features

- 🔍 Predict machine health using Machine Learning
- 🌐 User-friendly Flask web interface
- ⚡ Real-time prediction
- 📊 Uses multiple machine sensor parameters
- 🎨 Clean and responsive design

---

## 🛠️ Technologies Used

- Python
- Flask
- Pandas
- Scikit-learn
- Joblib
- HTML5
- CSS3

---

## 📂 Project Structure

```
predictive-maintenance-system/
│── app.py
│── train_model.py
│── model.pkl
│── requirements.txt
│── README.md
│── balanced_ai4i2020.csv
│── ai4i2020 copy.csv
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   ├── style.css
│   └── video/
│       └── background.mp4
```

---

## 📊 Input Parameters

The model uses the following machine parameters:

- Air Temperature (K)
- Process Temperature (K)
- Rotational Speed (RPM)
- Torque (Nm)
- Tool Wear (Minutes)

---

## 🧠 Machine Learning Model

The project uses trained Machine Learning models including:

- Decision Tree Classifier
- Random Forest Classifier

The best trained model is saved as:

```
model.pkl
```

---

## 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/rudra5090/predictive-maintenance-system.git
```

### Move into the project folder

```bash
cd predictive-maintenance-system
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5016
```

---

## 📷 Screenshots

### Home Page

_Add a screenshot here_

### Prediction Result

_Add another screenshot here_

---

## 📈 Example Prediction

| Air Temp | Process Temp | Speed | Torque | Tool Wear | Prediction |
|----------|--------------|-------|---------|------------|------------|
| 300 K | 310 K | 1500 RPM | 40 Nm | 50 min | Machine Health Normal |

---

## 🎯 Future Improvements

- Dashboard with analytics
- Prediction confidence score
- Database integration
- User login system
- Prediction history
- Export reports as PDF
- Cloud deployment

---

## 👨‍💻 Author

**Rudranarayan Debata**

GitHub: https://github.com/rudra5090

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

---

## 📜 License

This project is developed for learning and educational purposes.
