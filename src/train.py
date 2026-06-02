import os
import pickle
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

def train_production_pipeline():
    data_path = 'data/realtime_market_data.csv'
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Missing live data pipeline file: {data_path}")
        
    df = pd.read_csv(data_path)
    
    # Feature Selection and Target isolation
    features = ['volume_indicator', 'volatility_index', 'liquidity_score']
    X = df[features]
    y = df['market_trend_direction']
    
    # Corrected argument: test_size instead of test_split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print(f"Training shapes: Features {X_train.shape}, Target {y_train.shape}")
    
    # Define a robust production model instance
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # Model evaluation
    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    
    print("\n================ PRODUCTION MODEL REPORT ================")
    print(f"Student Developer: Hafiz Muhammad Qasim | SAP ID: 70145793")
    print(f"Calculated Pipeline Evaluation Accuracy: {accuracy * 100:.2f}%")
    print("=========================================================\n")
    
    # Atomic payload saving mechanism
    os.makedirs('src', exist_ok=True)
    with open('src/model.pkl', 'wb') as f:
        pickle.dump(model, f)
    print("Successfully exported trained production binary artifact: src/model.pkl")

if __name__ == "__main__":
    train_production_pipeline()
