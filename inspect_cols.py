import pickle
try:
    with open('feature_columns.pkl', 'rb') as f:
        cols = pickle.load(f)
    print("Full Feature Columns List:")
    for c in cols:
        print(c)
except Exception as e:
    print(e)
