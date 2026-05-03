import streamlit as st
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn import metrics

st.title("🌳 Decision Tree Comparison")

st.write("Click button to run models")

if st.button("Run Models"):

    data = load_iris()
    X = data.data
    y = data.target

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3)

    models = {
        "Gini": DecisionTreeClassifier(criterion='gini'),
        "Entropy": DecisionTreeClassifier(criterion='entropy'),
        "Max Depth 3": DecisionTreeClassifier(max_depth=3),
        "Max Depth 5": DecisionTreeClassifier(max_depth=5),
        "Min Split 4": DecisionTreeClassifier(min_samples_split=4),
        "Min Leaf 3": DecisionTreeClassifier(min_samples_leaf=3),
        "Max Features 2": DecisionTreeClassifier(max_features=2)
    }

    results = {}

    for name, model in models.items():
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        results[name] = metrics.accuracy_score(y_test, pred)

    df = pd.DataFrame(results.items(), columns=["Model", "Accuracy"])

    st.dataframe(df)
    st.bar_chart(df.set_index("Model"))