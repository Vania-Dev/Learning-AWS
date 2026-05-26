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

# Define bucket and optional folder prefix
BUCKET_NAME = "my-first-bucket-vaniadev-test-73"
FOLDER_PREFIX = "test/"  # Leave empty to list all files, or use "folder/" to filter by folder

# Create an S3 client object
s3_client = boto3.client(
    "s3",
    aws_access_key_id=aws_access_key_id,
    aws_secret_access_key=aws_secret_access_key,
    region_name="us-east-1",
)


def list_objects(bucket_name: str, folder_prefix: str = "") -> None:
    """
    Lists all objects inside an S3 bucket, optionally filtered by a folder prefix.
    Handles pagination to ensure all files are returned even in large buckets.

    Args:
        bucket_name: The name of the S3 bucket.
        folder_prefix: Optional folder path to filter results (e.g. "images/").
    """
    try:
        # Initialize a paginator for listing objects with the 'list_objects_v2' operation.
        paginator = s3_client.get_paginator("list_objects_v2")
        # Paginate through the bucket contents based on the provided prefix.
        pages = paginator.paginate(Bucket=bucket_name, Prefix=folder_prefix)

        all_objects = []
        # Iterate over all pages returned by the paginator and collect all 'Contents'.
        for page in pages:
            all_objects.extend(page.get("Contents", []))

        # Determine the location string for display purposes.
        location = f"{bucket_name}/{folder_prefix}" if folder_prefix else bucket_name

        if not all_objects:
            print(f"ℹ️  No files found in '{location}'.")
            return

        # Calculate the total size of all listed objects.
        total_size = sum(obj["Size"] for obj in all_objects)
        print(f"📂 Files in '{location}' ({len(all_objects)} file(s), {total_size:,} bytes total):\n")

        # Print details for each object found.
        for obj in all_objects:
            print(f"  - {obj['Key']} ({obj['Size']:,} bytes) | Last modified: {obj['LastModified'].strftime('%Y-%m-%d %H:%M:%S')}")

    except ClientError as e:
        # Handle AWS specific client errors.
        error_code = e.response["Error"]["Code"]

        if error_code == "NoSuchBucket":
            print(f"❌ Bucket '{bucket_name}' does not exist.")
        elif error_code in ("InvalidAccessKeyId", "SignatureDoesNotMatch"):
            print("❌ Invalid AWS credentials. Check your AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY.")
        elif error_code == "AccessDenied":
            print(f"❌ Access denied. Make sure your IAM user has s3:ListBucket permissions.")
        else:
            # Catch and report any other unexpected client errors.
            print(f"❌ Unexpected error: {e}")


if __name__ == "__main__":
    # Execute the object listing function when the script is run directly.
    list_objects(BUCKET_NAME, FOLDER_PREFIX)
