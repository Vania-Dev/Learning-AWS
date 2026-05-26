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

# Define bucket, source folder, and destination folder
BUCKET_NAME = "my-first-bucket-vaniadev-test-73"
SOURCE_FOLDER = "test/"   # Must end with '/'
DEST_FOLDER = "move/"    # Must end with '/'

# Create an S3 client object
s3_client = boto3.client(
    "s3",
    aws_access_key_id=aws_access_key_id,
    aws_secret_access_key=aws_secret_access_key,
    region_name="us-east-1",
)


def move_folder(bucket_name: str, source_prefix: str, dest_prefix: str) -> None:
    """
    Moves all objects from a source folder to a destination folder within the same S3 bucket.
    Each object is copied to the new location and then deleted from the original.

    Args:
        bucket_name: The name of the S3 bucket.
        source_prefix: The source folder path (e.g. 'Pycom_Latam_2025/').
        dest_prefix: The destination folder path (e.g. '2025/Pycon_Latam/').
    """
    try:
        # Use a paginator to list all objects in the source prefix, handling pagination automatically
        paginator = s3_client.get_paginator("list_objects_v2")
        pages = paginator.paginate(Bucket=bucket_name, Prefix=source_prefix)

        # Collect all object keys found in the source prefix
        all_objects = [
            obj
            for page in pages
            for obj in page.get("Contents", [])
        ]

        if not all_objects:
            print(f"ℹ️  No objects found in '{source_prefix}'. Nothing to move.")
            return

        print(f"🔍 Found {len(all_objects)} object(s) to move from '{source_prefix}' → '{dest_prefix}'\n")

        moved = 0
        failed = 0

        for obj in all_objects:
            source_key = obj["Key"]
            # Construct the destination key by replacing the source prefix with the destination prefix
            dest_key = source_key.replace(source_prefix, dest_prefix, 1)

            try:
                # Step 1: Copy object to destination location
                s3_client.copy_object(
                    Bucket=bucket_name,
                    CopySource={"Bucket": bucket_name, "Key": source_key},
                    Key=dest_key,
                )

                # Step 2: Delete original object only after successful copy to ensure data integrity
                s3_client.delete_object(Bucket=bucket_name, Key=source_key)

                print(f"  📦 Moved: {source_key} → {dest_key}")
                moved += 1

            except ClientError as e:
                # Handle errors specific to moving an individual object
                print(f"  ❌ Failed to move '{source_key}': {e}")
                failed += 1

        # Summary report after iterating through all objects
        print(f"\n✅ Move complete: {moved} moved, {failed} failed.")
        print(f"   Source: s3://{bucket_name}/{source_prefix}")
        print(f"   Destination: s3://{bucket_name}/{dest_prefix}")

    except ClientError as e:
        # Handle top-level S3 client errors (e.g., bucket doesn't exist, permissions)
        error_code = e.response["Error"]["Code"]

        if error_code == "NoSuchBucket":
            print(f"❌ Bucket '{bucket_name}' does not exist.")
        elif error_code in ("InvalidAccessKeyId", "SignatureDoesNotMatch"):
            print("❌ Invalid AWS credentials. Check your AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY.")
        elif error_code == "AccessDenied":
            print("❌ Access denied. Make sure your IAM user has s3:GetObject, s3:PutObject, and s3:DeleteObject permissions.")
        else:
            print(f"❌ Unexpected error during bucket operation: {e}")


if __name__ == "__main__":
    move_folder(BUCKET_NAME, SOURCE_FOLDER, DEST_FOLDER)
