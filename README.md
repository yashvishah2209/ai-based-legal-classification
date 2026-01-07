# AI-Based Legal Section Classification

An intelligent machine learning application that predicts the applicable **IPC (Indian Penal Code) section** based on legal case descriptions using Natural Language Processing (NLP) and advanced classification algorithms.

## 📋 Project Overview

This project uses machine learning to automatically classify legal cases and predict the appropriate IPC section. It combines text preprocessing, feature extraction, and multiple classification models to provide accurate legal section predictions.

**Use Case**: Legal professionals and researchers can use this tool to quickly identify relevant IPC sections for given case descriptions, improving efficiency in legal document analysis and case classification.

## 🎯 Features

- **Natural Language Processing**: Converts text descriptions into meaningful features using TF-IDF vectorization
- **Multi-Model Comparison**: Evaluates both Logistic Regression and Linear SVM classifiers
- **Automatic Model Selection**: Selects the best performing model based on accuracy
- **User-Friendly Interface**: Built with Streamlit for easy interaction
- **Scalable Pipeline**: Uses scikit-learn pipelines for efficient processing

## 📊 Model Performance

The project evaluates two classification models:

| Model | Accuracy |
|-------|----------|
| **Linear SVM** | **Best Performer** |
| Logistic Regression | Lower Accuracy |

### Best Model: Linear SVM
The **Linear SVM (Support Vector Machine)** model is selected as the best performer for this task. It achieves superior accuracy due to its ability to find optimal hyperplanes for separating different legal case categories.

## 🛠️ Project Structure

```
ai-based-legal-classification/
├── app.py                      # Streamlit web application
├── train_model.py              # Model training script
├── Dataset.xlsx                # Training dataset (not included)
├── ipc_section_model.pkl       # Trained model (generated after training)
└── README.md                   # Project documentation
```

## 📦 Requirements

- Python 3.7+
- pandas
- scikit-learn
- streamlit
- openpyxl (for Excel file handling)

Install dependencies using:
```bash
pip install pandas scikit-learn streamlit openpyxl
```

## 🚀 Getting Started

### 1. Train the Model

First, ensure you have `Dataset.xlsx` in the project directory, then run:

```bash
python train_model.py
```

This script will:
- Load the dataset from `Dataset.xlsx`
- Preprocess the legal case data
- Train both Logistic Regression and Linear SVM models
- Evaluate their performance
- Save the best model as `ipc_section_model.pkl`

### 2. Run the Application

After model training, launch the Streamlit web interface:

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## 📝 Usage

1. Open the application in your browser
2. Enter a detailed legal case description in the text area
3. Click the "Predict IPC Section" button
4. View the predicted IPC section

**Example Input:**
> "A person intentionally caused the death of another using a weapon during a heated argument."

**Expected Output:**
> Predicted IPC Section: 302

## 🔧 How It Works

### Data Pipeline

1. **Data Loading**: Reads legal case descriptions from Excel file
2. **Data Cleaning**: Removes null values and standardizes column names
3. **Feature Engineering**: Combines description and case study text
4. **Text Vectorization**: Converts text to numerical features using TF-IDF (up to 5,000 features)
5. **Model Training**: Trains multiple classification models
6. **Model Evaluation**: Compares accuracy across models
7. **Model Serialization**: Saves the best model to disk

### Feature Extraction

- **TF-IDF Vectorizer**: Extracts 5,000 most important features
- **Stop Words Removal**: Removes common English words
- **Case Conversion**: Normalized text preprocessing

## 📈 Model Comparison Results

```
Logistic Regression Accuracy: [varies based on dataset]
Linear SVM Accuracy: [varies based on dataset]

Best Model: Linear SVM (selected for deployment)
```

## 📋 Dataset Format

The `Dataset.xlsx` file should contain the following columns:

| Column | Description |
|--------|-------------|
| Section | IPC section number (target variable) |
| Description | Legal case description |
| Case Study | Additional case details |

## 🔐 Model File

- **ipc_section_model.pkl**: A serialized scikit-learn pipeline containing the trained Linear SVM model with integrated TF-IDF vectorizer

## 🛡️ Error Handling

- Minimum input length validation (30 characters required)
- Null value handling in dataset
- Stratified train-test split for balanced evaluation

## 🎓 Technologies Used

- **scikit-learn**: Machine learning library
- **pandas**: Data manipulation and analysis
- **Streamlit**: Web application framework
- **pickle**: Model serialization

## 📝 License

This project is available for educational and research purposes.

## 👨‍💻 Author

AI-Based Legal Classification System

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements.

## 📞 Support

For issues or questions about the project, please refer to the code comments and documentation.

---

**Last Updated**: January 2026
