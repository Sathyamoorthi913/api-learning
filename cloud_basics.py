import boto3
import os
from botocore.exceptions import NoCredentialsError
# ==========================================
# CONFIGURATION
# ==========================================
# Replace these strings with your actual AWS details
AWS_ACCESS_KEY = "AKIAS2WKW2WXV56I4CUQ"
AWS_SECRET_KEY = "gprNoXIRDgf/1NZDzJ+55ecfFuNlnjlqLEmepjqV"
BUCKET_NAME = "my-data-science-portfolio-bucket-2026"  # Must match your S3 bucket name exactly

LOCAL_FILE_PATH = "unfied_assest5_pipeline.csv"        # The file we created earlier
CLOUD_FILE_NAME = "raw_data/final_unified_portfolio.csv" # The target path inside the cloud bucket


# ==========================================
# CLOUD UPLOAD PIPELINE
# ==========================================
def upload_to_s3(local_file, bucket, s3_file):
    print(f"Connecting to AWS S3...")
    
    # Initialize the S3 client wrapper with your credentials
    s3 = boto3.client(
        's3',
        aws_access_key_id=AWS_ACCESS_KEY,
        aws_secret_access_key=AWS_SECRET_KEY
    )
    
    try:
        print(f"Uploading '{local_file}' to bucket '{bucket}'...")
        
        # Perform the actual upload operation
        s3.upload_file(local_file, bucket, s3_file)
        
        print("\n--- Upload Successful! ---")
        print(f"Your data is now safely stored in the cloud at: s3://{bucket}/{s3_file}")
        return True
        
    except FileNotFoundError:
        print(f"Error: The local file '{local_file}' was not found. Make sure it's in the same folder!")
        return False
    except NoCredentialsError:
        print("Error: AWS credentials were missing or invalid. Check your Access Keys.")
        return False
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return False

# Execute the upload pipeline
if __name__ == "__main__":
    if os.path.exists(LOCAL_FILE_PATH):
        upload_to_s3(LOCAL_FILE_PATH, BUCKET_NAME, CLOUD_FILE_NAME)
    else:
        print(f"Error: Please run your Phase 1 & 2 script first to generate '{LOCAL_FILE_PATH}'!")