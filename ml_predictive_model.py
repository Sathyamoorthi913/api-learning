import boto3
import os
import io
import pandas as pd 
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error,r2_score

print("downloading dataset from s3 aws cloud basics")
AWS_ACCESS_KEY= os.environ.get('AWS_ACCESS_KEY_ID','')
AWS_SECRET_KEY=os.environ.get('AWS_SECRET_ACCESS_KEY','')
BUCKET_NAME="my-data-science-portfolio-bucket-2026"
CLOUD_FILE_NAME="raw_data/final_unified_portfolio.csv"
 
s3=boto3.client('s3',aws_access_key_id=AWS_ACCESS_KEY,aws_secret_access_key=AWS_SECRET_KEY)
s3_object=s3.get_object(Bucket=BUCKET_NAME, Key=CLOUD_FILE_NAME)

df = pd.read_csv(io.BytesIO(s3_object['Body'].read()))
print(f"-> Successfully loaded data shape: {df.shape}")

# ==========================================
# 2. DATA PREPROCESSING PHASE
# ==========================================
print("\n[2/4] Preprocessing columns for the ML model...")

# Clean up column names just in case there are case issues
df.columns = df.columns.str.lower()

# ML models cannot read raw strings like "cryptocurrency" or "Three". 
# We use One-Hot Encoding to convert categorical text columns into 0s and 1s.
df_encoded = pd.get_dummies(df, columns=['category'], drop_first=True)

# Define our Features (X) and our target Target Label (y)
# We drop 'asset_name' because names don't help predict mathematical value, and 'value_usd' because it's the target!
X = df_encoded.drop(columns=['assest_name', 'value_usd'])
y = df_encoded['value_usd']

# Split the data: 80% for training patterns, 20% for testing prediction accuracy
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(f"-> Training features count: {X_train.shape[0]} | Testing features count: {X_test.shape[0]}")

# ==========================================
# 3. MODEL TRAINING PHASE
# ==========================================
print("\n[3/4] Initializing and training Random Forest Regressor...")

# Initialize the machine learning algorithm
model = RandomForestRegressor(n_estimators=100, random_state=42)

# Train the model by letting it look at the training features and answers
model.fit(X_train, y_train)
print("-> Model training complete.")

# ==========================================
# 4. EVALUATION PHASE
# ==========================================
print("\n[4/4] Evaluating predictive model performance...")

# Ask the trained model to predict values for the hidden test features
predictions = model.predict(X_test)

# Calculate Evaluation Metrics
# MAE tells us, on average, how many dollars ($) our predictions are off by
mae = mean_absolute_error(y_test, predictions)

# R² Score measures how much variance the model can explain (1.0 is a perfect score)
r2 = r2_score(y_test, predictions)

print("\n--- MODEL PERFORMANCE METRICS ---")
print(f"Mean Absolute Error (MAE): ${mae:.2f}")
print(f"Model Variance Score (R²): {r2:.4f}")

# Display a quick side-by-side comparison snippet
comparison_df = pd.DataFrame({'Actual Value': y_test, 'Predicted Value': predictions})
print("\nSample Predictions vs Reality:")
print(comparison_df.head())