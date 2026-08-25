# Predictive Maintenance System

A Machine Learning web application that predicts whether a machine is likely to fail from sensor readings. Built with **Python, Flask, Pandas, Scikit-learn, Joblib, HTML, and CSS**.

## Overview

The application accepts machine sensor values and uses a trained classifier to estimate machine health. It is designed as a learning project demonstrating the path from tabular data and model training to a simple web interface.

## Features

- Machine-health prediction from sensor inputs
- Flask web interface
- Trained scikit-learn model served through Flask
- Separate training and inference scripts
- Clear input schema and local setup instructions

## Input features

| Feature | Unit |
|---|---|
| Air Temperature | K |
| Process Temperature | K |
| Rotational Speed | RPM |
| Torque | Nm |
| Tool Wear | minutes |

## Models

The project includes experiments with Decision Tree and Random Forest classifiers. The trained inference artifact is stored as `model.pkl`.

> **Reproducibility note:** model performance should be reported together with the dataset version, preprocessing steps, train/test split, and evaluation metric. The repository does not currently claim a benchmark until those details are recorded.

## Repository structure

```text
predictive-maintenance-system/
├── app.py
├── train_model.py
├── model.pkl
├── requirements.txt
├── balanced_ai4i2020.csv
├── ai4i2020 copy.csv
├── templates/
│   ├── index.html
│   └── result.html
└── static/
    ├── style.css
    └── video/
        └── background.mp4
```

## Setup

```bash
git clone https://github.com/rudra5090/predictive-maintenance-system.git
cd predictive-maintenance-system
python -m pip install -r requirements.txt
```

## Run locally

```bash
python app.py
```

Then open `http://127.0.0.1:5016` in a browser.

## Development workflow

1. Open an issue describing a focused improvement.
2. Create a feature or fix branch.
3. Update code and documentation together when behavior changes.
4. Verify the application locally.
5. Open a pull request with a clear testing note.

## Future improvements

- Add reproducible evaluation metrics
- Add prediction confidence
- Add prediction history and database storage
- Add automated tests for the Flask routes
- Add cloud deployment

## License

This project is developed for learning and educational purposes.

## Author

**Rudranarayan Debata** — [GitHub](https://github.com/rudra5090)
