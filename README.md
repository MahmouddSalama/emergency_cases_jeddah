# Emergency Case Diagnosis & Hospital Recommendation System (Jeddah) 🏥

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://emergency-cases-jeddah.streamlit.app/)
[![GitHub license](https://img.shields.io/github/license/MahmouddSalama/emergency_cases_jeddah)](https://github.com/MahmouddSalama/emergency_cases_jeddah/blob/main/LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/MahmouddSalama/emergency_cases_jeddah)](https://github.com/MahmouddSalama/emergency_cases_jeddah/stargazers)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/release/python-380/)

An AI-powered system designed to assist in emergency triage and hospital navigation in Jeddah, Saudi Arabia. This application predicts the potential diagnosis based on clinical clinical data and symptoms, then recommends the most suitable medical center based on the diagnosis and the patient's location.

---

## 🚀 Features

- **Instant Diagnosis Prediction**: Uses Random Forest models to analyze clinical data (BP, temperature, sugar) and symptoms.
- **Smart Hospital Matching**: Recommends hospitals in Jeddah, Rabigh, Thuwal, and Dhahban based on the predicted diagnosis.
- **Interactive UI**: A user-friendly Arabic interface built with Streamlit.
- **Comprehensive Data**: Pre-trained on a dataset of emergency cases specific to the Jeddah region.
- **Modular Architecture**: Separate modules for data processing, model training, and deployment.

---

## 🛠️ Tech Stack

- **Framework**: [Streamlit](https://streamlit.io/)
- **Data Handling**: [Pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/)
- **Machine Learning**: [Scikit-learn](https://scikit-learn.org/)
- **Model Persistence**: [Joblib](https://joblib.readthedocs.io/)
- **Language**: Python (Arabic interface support)

---

## 📂 Project Structure

```text
emergency_cases_jeddah/
├── data/                       # Datasets used for training
│   ├── emergency_cases_jeddah_updated.csv
│   └── emergency_cases_jeddah_updated_with_hospitals.csv
├── deploy/                     # Streamlit application deployment
│   └── app.py                  # Main entry point
├── screens/                    # Screenshots and UI design assets
├── weights/                    # Pre-trained ML models (PKL files)
│   ├── desesis.pkl             # Diagnosis classification model
│   ├── hospital_predictor.pkl  # Hospital recommendation model
│   └── label_encoders.pkl      # Categorical data encoders
├── videos/                     # Application demo video
├── model.ipynb                 # Development and training notebook
├── requirements.txt            # Dependency list
└── README.md                   # Project documentation
```

---

## ⚙️ Installation

### Prerequisites
- Python 3.8 or higher.
- `pip` (Python package manager).

### Steps
1. **Clone the repository**:
   ```bash
   git clone https://github.com/MahmouddSalama/emergency_cases_jeddah.git
   cd emergency_cases_jeddah
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up model weights**: Ensure all `.pkl` files are in the `weights/` directory as referenced in the code.

---

## 💡 Usage

To run the application locally:

```bash
streamlit run deploy/app.py
```

Once running, you can enter clinical measurements (Systolic/Diastolic BP, Temperature, Sugar levels) and select symptoms to receive an instant medical recommendation.

---

## 📸 Visuals

### Application Demo
![Application Demo](videos/deom.mp4)

### UI Preview
| Diagnosis Module | Hospital Recommendation |
| :---: | :---: |
| ![Screen 1](screens/design/SNAG-25040323204500.png) | ![Screen 2](screens/design/SNAG-25040323212800.png) |

---

## 🤝 Contributing

Contributions are welcome! If you'd like to improve the model or the UI:
1. Fork the Project.
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`).
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`).
4. Push to the Branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

---

## 📜 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 👤 Author

**Mahmoud Salama**
- GitHub: [@MahmouddSalama](https://github.com/MahmouddSalama)

---

## 🙏 Acknowledgements

- Special thanks to the healthcare data providers in the Jeddah region.
- Inspired by modern medical triage systems.
