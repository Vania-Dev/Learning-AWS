import boto3
import os
from botocore.exceptions import ClientError
from dotenv import load_dotenv

# Load environment variables from a .env file
load_dotenv()

# Retrieve AWS credentials from environment variables
aws_access_key_id = os.environ.get("AWS_ACCESS_KEY_ID")
aws_secret_access_key = os.environ.get("AWS_SECRET_ACCESS_KEY")

# Validate that credentials are present
if not aws_access_key_id or not aws_secret_access_key:
    raise EnvironmentError("AWS credentials not found. Make sure your .env file is set up correctly.")

# Define bucket, S3 folder, and local folder
BUCKET_NAME = "my-first-bucket-vaniadev-test-73"
S3_FOLDER = "test/"  # Must end with '/'
LOCAL_FOLDER = "files"       # Local directory containing files to upload

# Supported image extensions
SUPPORTED_EXTS = (".txt")

# Create an S3 client object
s3_client = boto3.client(
    "s3",
    aws_access_key_id=aws_access_key_id,
    aws_secret_access_key=aws_secret_access_key,
    region_name="us-east-1",
)


def create_s3_folder(bucket_name: str, folder_path: str) -> None:
    """
    Creates a virtual folder in S3 by uploading a zero-byte object.

    Args:
        bucket_name: The name of the S3 bucket.
        folder_path: The folder path to create (e.g. '2026/04_ABRIL/').
    """
    # Ensure the folder path ends with a slash for correct S3 key representation
    if not folder_path.endswith("/"):
        folder_path += "/"

    try:
        # Use put_object to create the zero-byte object that represents the folder
        s3_client.put_object(Bucket=bucket_name, Key=folder_path)
        print(f"📁 Folder '{folder_path}' created in bucket '{bucket_name}'.")

    except ClientError as e:
        # Handle specific AWS exceptions
        error_code = e.response["Error"]["Code"]

        if error_code == "NoSuchBucket":
            print(f"❌ Bucket '{bucket_name}' does not exist.")
        elif error_code in ("InvalidAccessKeyId", "SignatureDoesNotMatch"):
            print("❌ Invalid AWS credentials. Check your AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY.")
        elif error_code == "AccessDenied":
            print("❌ Access denied. Make sure your IAM user has s3:PutObject permissions.")
        else:
            # Print any other unexpected client errors
            print(f"❌ Unexpected error creating folder: {e}")
        # Re-raise the exception after printing helpful messages
        raise


def upload_files(bucket_name: str, local_dir: str, s3_folder: str) -> None:
    """
    Uploads all supported files from a local directory to an S3 folder.

    Args:
        bucket_name: The name of the S3 bucket.
        local_dir: Path to the local directory containing files.
        s3_folder: The S3 folder prefix where files will be uploaded.
    """
    # Check if the local source directory exists before proceeding
    if not os.path.isdir(local_dir):
        print(f"❌ Local folder '{local_dir}' does not exist or is not a directory.")
        return

    # List all files in the local directory that match the supported extensions
    image_files = [
        f for f in os.listdir(local_dir)
        if f.lower().endswith(SUPPORTED_EXTS)
    ]

    # Inform the user if no files are found
    if not image_files:
        print(f"ℹ️  No supported files found in '{local_dir}'.")
        print(f"   Supported formats: {', '.join(SUPPORTED_EXTS)}")
        return

    uploaded = 0
    failed = 0

    # Iterate through each found image file
    for filename in image_files:
        # Construct the full local path
        local_path = os.path.join(local_dir, filename)
        # Construct the final S3 key, combining the folder prefix and filename
        s3_key = f"{s3_folder}{filename}"

        try:
            # Upload the file using the boto3 client method
            s3_client.upload_file(local_path, bucket_name, s3_key)
            print(f"  📤 Uploaded: {filename}")
            uploaded += 1

        except ClientError as e:
            # Catch and report specific S3 upload failures
            print(f"  ❌ Failed to upload '{filename}': {e}")
            failed += 1

    # Summary report of the upload process
    print(f"\n✅ Upload complete: {uploaded} uploaded, {failed} failed → s3://{bucket_name}/{s3_folder}")


if __name__ == "__main__":
    # Execute the sequence: first ensure the target folder exists, then upload files
    create_s3_folder(BUCKET_NAME, S3_FOLDER)
    upload_files(BUCKET_NAME, LOCAL_FOLDER, S3_FOLDER)
