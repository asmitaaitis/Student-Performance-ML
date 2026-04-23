# Student Performance Predictor (Improved - No Warning)

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Create dataset
data = {
    'hours_studied': [1, 2, 3, 4, 5, 6, 7, 8],
    'attendance': [50, 55, 60, 65, 70, 75, 80, 90],
    'marks': [30, 35, 45, 50, 60, 65, 75, 85]
}

df = pd.DataFrame(data)

# Features and target
X = df[['hours_studied', 'attendance']]
y = df['marks']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predictions on test data
predictions = model.predict(X_test)

print("\nSample Predictions:")
for i in range(len(predictions)):
    print(f"Predicted: {predictions[i]:.2f}, Actual: {y_test.iloc[i]}")

# ----------- User Input Section -----------

print("\nEnter student details:")

while True:
    try:
        hours = float(input("Hours studied: "))
        attendance = float(input("Attendance (%): "))

        # Create DataFrame with correct column names (FIX)
        input_data = pd.DataFrame(
            [[hours, attendance]],
            columns=['hours_studied', 'attendance']
        )

        # Predict
        result = model.predict(input_data)

        print(f"📊 Predicted Marks: {result[0]:.2f}")

    except:
        print("Invalid input. Try again.")

    cont = input("Continue? (yes/no): ")
    if cont.lower() != 'yes':
        print("Exiting...")
        break