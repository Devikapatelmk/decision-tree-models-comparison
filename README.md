# 🌳 Decision Tree Streamlit App

📌 Overview
This project is a Streamlit-based web application that implements and compares 7 different Decision Tree models on the Iris dataset.
It provides performance evaluation, visualization, and an interactive UI running on localhost.

# 🚀 Features

✅ Implements 7 Decision Tree configurations
📊 Accuracy comparison table
📈 Interactive bar chart visualization
🌳 Decision Tree diagram visualization
🎛️ Model selection dropdown
💻 Runs on localhost using Streamlit


# 🧠 Models Implemented

Gini Index (CART)
Entropy (ID3)
Max Depth = 3
Max Depth = 5
Min Samples Split = 4
Min Samples Leaf = 3
Max Features = 2


# 📊 Dataset


Iris Dataset (from sklearn)
150 samples
4 features
3 classes
⚙️ Installation
git clone https://github.com/your-username/decision-tree-streamlit-app.git
cd decision-tree-streamlit-app
pip install -r requirements.txt
# ▶️ Run the App


python -m streamlit run app.py

Then open:

http://localhost:8501
# 📸 Output

Displays model accuracy comparison
Shows bar chart of performance
Visualizes selected decision tree


# 📁 Project Structure
decision-tree-streamlit-app/
│
├── app.py
├── model.py
├── requirements.txt
└── README.md

# 🎯 Objective
To analyze and compare different Decision Tree configurations and understand how hyperparameters affect model performance.
