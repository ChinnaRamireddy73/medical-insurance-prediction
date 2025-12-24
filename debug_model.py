import joblib
import pickle
import sys

print(f"Python ver: {sys.version}")

file_path = 'medical_cost_random_forest_model.pkl'

print(f"Attempting to load {file_path}...")

try:
    with open(file_path, 'rb') as f:
        content = f.read(100)
        print(f"First 100 bytes: {content}")
        f.seek(0)
        model = pickle.load(f)
    print("Success with pickle!")
except Exception as e:
    print(f"Pickle failed: {e}")

try:
    model = joblib.load(file_path)
    print("Success with joblib!")
except Exception as e:
    print(f"Joblib failed: {e}")
