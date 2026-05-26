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

# Define the bucket name to delete
BUCKET_NAME = "my-first-bucket-vaniadev-test-73"  # Replace with your bucket name

# Create an S3 resource object
s3_resource = boto3.resource(
    "s3",
    aws_access_key_id=aws_access_key_id,
    aws_secret_access_key=aws_secret_access_key,
    region_name="us-east-1",
)


def delete_all_objects(bucket) -> int:
    """
    Deletes all objects and versioned objects inside a bucket.

    Args:
        bucket: The S3 Bucket resource object.

    Returns:
        Total number of objects deleted.
    """
    total_deleted = 0

    # Delete all regular objects (non-versioned)
    objects = list(bucket.objects.all())
    if objects:
        response = bucket.delete_objects(
            Delete={"Objects": [{"Key": obj.key} for obj in objects]}
        )
        deleted = response.get("Deleted", [])
        total_deleted += len(deleted)
        print(f"  🗑️  {len(deleted)} object(s) deleted.")
    else:
        print("  ℹ️  No objects found in bucket.")

    # Delete all versioned objects (if versioning is enabled)
    versioned_objects = list(bucket.object_versions.all())
    if versioned_objects:
        response = bucket.delete_objects(
            Delete={
                "Objects": [
                    {"Key": v.object_key, "VersionId": v.id}
                    for v in versioned_objects
                ]
            }
        )
        deleted = response.get("Deleted", [])
        total_deleted += len(deleted)
        print(f"  🗑️  {len(deleted)} versioned object(s) deleted.")

    return total_deleted


def delete_bucket(bucket_name: str) -> None:
    """
    Deletes all objects inside the bucket and then deletes the bucket itself.

    Args:
        bucket_name: The name of the bucket to delete.
    """
    try:
        bucket = s3_resource.Bucket(bucket_name)

        # Confirm the bucket exists before proceeding
        bucket.load()

        # Safety confirmation prompt
        confirm = input(
            f"\n⚠️  You are about to permanently delete bucket '{bucket_name}' "
            f"and ALL its contents.\nType the bucket name to confirm: "
        )
        if confirm.strip() != bucket_name:
            print("❌ Confirmation failed. Operation cancelled.")
            return

        print(f"\n🔍 Deleting contents of bucket '{bucket_name}'...")
        total_deleted = delete_all_objects(bucket)

        # Delete the bucket itself
        bucket.delete()
        print(f"\n✅ Bucket '{bucket_name}' and {total_deleted} object(s) deleted successfully.")

    except ClientError as e:
        error_code = e.response["Error"]["Code"]

        if error_code == "NoSuchBucket":
            print(f"❌ Bucket '{bucket_name}' does not exist.")
        elif error_code in ("InvalidAccessKeyId", "SignatureDoesNotMatch"):
            print("❌ Invalid AWS credentials. Check your AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY.")
        elif error_code == "AccessDenied":
            print(f"❌ Access denied. Make sure your IAM user has s3:DeleteBucket and s3:DeleteObject permissions.")
        else:
            print(f"❌ Unexpected error: {e}")


if __name__ == "__main__":
    delete_bucket(BUCKET_NAME)
