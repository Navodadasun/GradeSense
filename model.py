import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Load dataset
df = pd.read_csv("data/student-mat.csv")

# Convert categorical columns
df = pd.get_dummies(df, drop_first=True)

# Features and target
X = df.drop("G3", axis=1)
y = df["G3"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Prediction function
def predict_grade(input_data):
    input_df = pd.DataFrame([input_data])
    input_df = pd.get_dummies(input_df)

    # Align columns
    input_df = input_df.reindex(columns=X.columns, fill_value=0)

    prediction = model.predict(input_df)[0]

    # Keep grade between 0 and 100
    return max(0, min(100, prediction))
