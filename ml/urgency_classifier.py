import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import pickle
import os

# 1. Generate Synthetic Surgical Data
def generate_data(samples=1000):
    np.random.seed(42)
    data = {

        'age': np.random.randint(1, 90, samples),
        'systolic_bp': np.random.randint(90, 180, samples),
        'heart_rate': np.random.randint(50, 150, samples),
        'oxygen_saturation': np.random.randint(85, 100, samples),
        'temperature': np.random.uniform(36, 40, samples),
        'pain_severity': np.random.randint(1, 11, samples),
        'bleeding_present': np.random.randint(0, 2, samples),
        'hours_since_onset': np.random.randint(0, 48, samples)
}
    df = pd.DataFrame(data)
    
    # Logic: If oxygen is low or pain is high, it's likely high urgency (Level 1 or 2)
    df['urgency_level'] = 'Green'

# RED
    df.loc[
        (df['systolic_bp'] < 90) |
        (df['heart_rate'] > 120) |
        (df['oxygen_saturation'] < 90) |
        (df['bleeding_present'] == 1),
        'urgency_level'
    ] = 'Red'

# YELLOW
    df.loc[
        (df['urgency_level'] != 'Red') &
    (
            (df['pain_severity'] >= 7) |
            (df['temperature'] > 38) |
            (df['hours_since_onset'] > 12)
    ),
    'urgency_level'
    ] = 'Yellow'

    return df

print("Step 1: Generating surgical case data...")
df = generate_data()

# 2. Train the Model
X = df[
    [
        'age',
        'systolic_bp',
        'heart_rate',
        'oxygen_saturation',
        'temperature',
        'pain_severity',
        'bleeding_present',
        'hours_since_onset'
    ]
]
y = df['urgency_level']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Step 2: Training Random Forest model...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)
print(f"Model Training Complete. Accuracy: {accuracy * 100:.2f}%")

# 3. Save the Model
model_path = 'urgency_classifier.pkl'
with open(model_path, 'wb') as f:
    pickle.dump(model, f)

print(f"Step 3: Model saved successfully as '{model_path}'")