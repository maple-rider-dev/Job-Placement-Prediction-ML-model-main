# Nexa — CS/IT Job Placement Predictor 🚀

### AI-Powered Career Readiness & Job Placement Prediction System

An intelligent Machine Learning application designed to estimate the entry-level job placement likelihood of Computer Science and IT students based on their academic performance, technical skills, coding practice, projects, internships, certifications, and career-readiness indicators.

Nexa transforms multiple student profile attributes into a data-driven prediction, helping students understand their career readiness and identify areas for improvement.

---

## 🎯 Project Overview

Getting an entry-level job in the technology industry requires more than just an academic degree. Technical knowledge, problem-solving ability, practical projects, internships, and professional skills all contribute to career readiness.

**Nexa** explores how Machine Learning can be used to analyze these different factors and estimate a student's likelihood of securing an entry-level CS/IT job.

The application collects student profile information, processes it through a trained Machine Learning pipeline, and generates a placement prediction with a probability score and profile-development insights.

### Key Objectives

- Analyze academic and technical profiles of CS/IT students.
- Explore the relationship between coding practice and career readiness.
- Evaluate the importance of projects, internships, and certifications.
- Build an end-to-end Machine Learning prediction pipeline.
- Develop an interactive application for real-time model inference.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| Academic Analysis | Evaluates CGPA, backlogs, and degree |
| Coding Assessment | Considers DSA level, LeetCode problems, streaks, and competitive programming rating |
| Technical Profile | Evaluates programming languages, technical skills, and specialization |
| Project Analysis | Considers total projects, major projects, deployed projects, and GitHub repositories |
| Internship Assessment | Evaluates internship type, count, and duration |
| Certifications | Considers certifications, hackathons, and achievements |
| Career Readiness | Includes resume, communication, aptitude, and technical interview scores |
| Prediction Engine | Generates a placement classification and model probability |
| Profile Insights | Provides descriptive suggestions based on submitted profile information |

---

## 🧠 Machine Learning Implementation

This project implements an end-to-end Machine Learning workflow.

### Models Evaluated

Three classification algorithms are evaluated:

1. Logistic Regression
2. Gaussian Naive Bayes
3. K-Nearest Neighbors (KNN)

The model selection process uses stratified 5-fold cross-validation with F1-score as the selection metric.

### Data Preprocessing

The training pipeline includes:

- Missing value imputation.
- StandardScaler for numerical features.
- OneHotEncoder for categorical features.
- ColumnTransformer for managing different feature types.
- Scikit-learn Pipeline for combining preprocessing and classification.

The selected complete pipeline is saved using Joblib and reused by the Streamlit application.

### Model Evaluation Metrics

The current synthetic-data experiment selected Logistic Regression.

| Evaluation Metric | Result |
|---|---:|
| Accuracy | 71.25% |
| Precision | 74.19% |
| Recall | 86.79% |
| F1-Score | 80.00% |
| ROC-AUC | 74.79% |

**Important:** These metrics are obtained from synthetic development data. They demonstrate the implementation and evaluation of the ML pipeline, not verified real-world job placement performance.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computations |
| Scikit-learn | Machine Learning and preprocessing |
| Streamlit | Interactive web application |
| Joblib | Model serialization and loading |
| HTML & CSS | Interface customization |
| Git & GitHub | Version control and project management |

---

## ⚙️ How It Works

The application follows a structured Machine Learning workflow:

```text
Student Profile
      |
      ▼
Input Collection
      |
      ▼
Input Validation
      |
      ▼
Data Preprocessing
      |
      ▼
Trained ML Pipeline
      |
      ▼
Placement Prediction
      |
      ▼
Probability & Profile Insights
      |
      ▼
Results Displayed in Streamlit
```

### Prediction Workflow

1. The student enters academic, coding, technical, and professional profile information.
2. The application validates the submitted information.
3. The input is converted into the feature format expected by the trained model.
4. The preprocessing pipeline transforms numerical and categorical features.
5. The trained classification model generates a prediction.
6. The application displays the prediction, probability, and descriptive profile insights.

---

## 📂 Project Structure

```text
Nexa/
│
├── app.py
│
├── generate_synthetic_data.py
├── train_model.py
│
├── requirements.txt
│
├── data/
│   └── cs_it_placement_data.csv
│
├── models/
│   └── placement_pipeline.joblib
│
├── reports/
│   └── metrics.json
│
└── utils/
    ├── __init__.py
    └── validation.py
```

---

## 🚀 Getting Started

Follow these instructions to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
```

### 2. Navigate to the Project Directory

```bash
cd YOUR_REPOSITORY
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

**Windows PowerShell:**

```powershell
venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Generate Dataset (Optional)

```bash
python generate_synthetic_data.py
```

### 7. Train the Machine Learning Model (Optional)

```bash
python train_model.py
```

This evaluates the candidate classifiers, selects the model using cross-validation, and saves the trained pipeline.

### 8. Launch the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access the application.

**Note:** The repository includes a pre-trained pipeline. You do not need to retrain it before running the application if the model file and compatible dependencies are present.

---

## 📊 Dataset Information

The current development dataset contains **1,200 synthetic records**.

It includes 26 input features covering:

- Academic performance
- Coding and problem-solving
- Technical skills
- Projects and GitHub activity
- Internships and certifications
- Professional and interview readiness

The target variable is:

`placement_status`

The project uses generated development data rather than verified historical recruitment records.

---

## 🔮 Future Improvements

Potential directions for further development include:

- Integrating a representative real-world placement dataset.
- Comparing additional classification algorithms.
- Improving model evaluation and probability calibration.
- Adding explainable AI using SHAP or feature importance.
- Building personalized skill-development recommendations.
- Integrating resume analysis.
- Developing a student career-readiness dashboard.
- Deploying the application to a cloud platform.

---

## ⚠️ Disclaimer

Nexa is an educational Machine Learning project and is not a professional recruitment or hiring decision system.

The current model is trained using synthetic data. Its predictions should not be interpreted as actual employment probabilities, guaranteed placement outcomes, or validated assessments of employability.

Real-world use would require representative, consented, and appropriately audited recruitment data.

---

## 👨‍💻 About the Project

**Nexa — CS/IT Job Placement Predictor**

Developed as a practical exploration of Machine Learning, predictive analytics, data preprocessing, model evaluation, and application development.

This project demonstrates the implementation of an end-to-end ML workflow, from dataset generation and model training to interactive prediction through a web application.

### Built With ❤️ Using Python & Machine Learning

⭐ If you find this project interesting, consider giving the repository a star!
