# Diabetes Prediction Machine Learning Project

A comprehensive machine learning project for predicting diabetes using various classification algorithms and ensemble methods.

## 📊 Project Overview

This project implements a diabetes prediction system using the Pima Indians Diabetes Database. The system employs multiple machine learning algorithms including Random Forest, XGBoost, Gradient Boosting, and ensemble methods to achieve high prediction accuracy.

## 🚀 Features

- **Multiple ML Algorithms**: Logistic Regression, Random Forest, Gradient Boosting, XGBoost, SVM
- **Ensemble Methods**: Stacking and Voting classifiers for improved performance
- **Hyperparameter Tuning**: GridSearchCV for optimal model configuration
- **Interactive Web Interface**: Gradio-based user interface for real-time predictions
- **Comprehensive Data Analysis**: Exploratory data analysis with visualizations
- **Model Persistence**: Pickle-based model serialization for deployment

## 📁 Project Structure

```
├── ML_final_diabetes_prediction.ipynb  # Main ML notebook with complete pipeline
├── app.py                              # Gradio web application
├── diabetes.csv                        # Dataset (768 samples, 9 features)
├── diabetes_model.pkl                  # Trained Random Forest model
├── requirements.txt                    # Python dependencies
└── README.md                          # This file
```

## 🛠️ Technologies Used

- **Python**: Core programming language
- **scikit-learn**: Machine learning algorithms and preprocessing
- **XGBoost**: Gradient boosting framework
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **matplotlib & seaborn**: Data visualization
- **gradio**: Web interface framework
- **pickle**: Model serialization

## 📊 Dataset

The project uses the **Pima Indians Diabetes Database** with the following features:

- **Pregnancies**: Number of pregnancies
- **Glucose**: Plasma glucose concentration
- **BloodPressure**: Diastolic blood pressure (mm Hg)
- **SkinThickness**: Triceps skinfold thickness (mm)
- **Insulin**: 2-Hour serum insulin (mu U/ml)
- **BMI**: Body mass index (weight in kg/(height in m)²)
- **DiabetesPedigreeFunction**: Diabetes pedigree function
- **Age**: Age in years
- **Outcome**: Target variable (0: Non-diabetic, 1: Diabetic)

**Dataset Statistics:**
- Total samples: 768
- Non-diabetic: 500 (65.1%)
- Diabetic: 268 (34.9%)

## 🎯 Model Performance

The best performing model achieved the following metrics:

| Model | Accuracy |
|--------|----------|
| Random Forest (Optimized) | **75.52%** |
| Random Forest (Default) | 75.00% |
| Stacking Classifier | 75.00% |
| SVM | 75.00% |
| Voting Classifier | 74.48% |
| Logistic Regression | 73.44% |
| XGBoost | 72.92% |
| Gradient Boosting | 72.40% |

**Final Model Configuration:**
- Algorithm: Random Forest
- n_estimators: 100
- max_depth: 20
- max_features: 'sqrt'
- min_samples_split: 5
- min_samples_leaf: 1
- random_state: 42

## 📈 Model Evaluation

### Classification Report (Final Model)
```
              precision    recall  f1-score   support

           0       0.79      0.82      0.80       125
           1       0.64      0.58      0.61        67

    accuracy                           0.74       192
   macro avg       0.71      0.70      0.71       192
weighted avg       0.73      0.74      0.74       192
```

### Confusion Matrix
```
[[103  22]
 [ 28  39]]
```

## 🚀 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd diabetes-prediction-ml
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 🖥️ Usage

### Running the Web Application

1. **Start the Gradio interface:**
   ```bash
   python app.py
   ```

2. **Access the application:**
   - Open the provided URL in your browser
   - Enter the health parameters in the input fields
   - Click "Submit" to get the prediction

### Running the ML Pipeline

1. **Open the Jupyter notebook:**
   ```bash
   jupyter notebook ML_final_diabetes_prediction.ipynb
   ```

2. **Execute cells sequentially** to:
   - Load and explore the dataset
   - Perform data preprocessing
   - Train multiple models
   - Evaluate performance
   - Generate visualizations

## 📊 Feature Importance

The most influential features for diabetes prediction are:

1. **Glucose** (0.467 correlation)
2. **BMI** (0.293 correlation)
3. **Age** (0.238 correlation)
4. **Pregnancies** (0.222 correlation)
5. **DiabetesPedigreeFunction** (0.174 correlation)

## 🔧 Model Pipeline

The complete ML pipeline includes:

1. **Data Loading & Exploration**
   - Load CSV dataset
   - Basic statistics and info
   - Correlation analysis
   - Outlier detection

2. **Data Preprocessing**
   - Missing value imputation (mean strategy)
   - Feature scaling (StandardScaler)
   - Train-test split (75:25 ratio, stratified)

3. **Model Training**
   - Multiple algorithm comparison
   - Hyperparameter tuning with GridSearchCV
   - Cross-validation (5-fold)

4. **Model Evaluation**
   - Accuracy metrics
   - Classification report
   - Confusion matrix
   - Feature importance analysis

5. **Model Deployment**
   - Model serialization with pickle
   - Gradio web interface
   - Real-time prediction

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 Author

**Mahbub Ul Alam Bhuiyan**
- **Email**: [nibirbhuiyan18@gmail.com](nibirbhuiyan18@gmail.com)
- **LinkedIn**: [linkedin.com/in/mahbub-ul-alam-bhuiyan-289bb8294](linkedin.com/in/mahbub-ul-alam-bhuiyan-289bb8294)
- **GitHub**: [https://github.com/Mahbub0001](https://github.com/Mahbub0001)


## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Kaggle** for providing the Pima Indians Diabetes Database
- **scikit-learn** team for the excellent ML library
- **Gradio** team for the easy-to-use web interface framework

## 🔮 Future Enhancements

- [ ] Add more advanced feature engineering techniques
- [ ] Implement deep learning models (Neural Networks)
- [ ] Add model interpretability with SHAP values
- [ ] Deploy as a REST API
- [ ] Add data augmentation techniques
- [ ] Implement real-time monitoring and logging
- [ ] Add multi-language support to the web interface

---

**Note**: This model is for educational purposes and should not be used as a substitute for professional medical advice. Always consult healthcare professionals for medical diagnoses and treatments.
