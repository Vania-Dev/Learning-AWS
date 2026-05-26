import boto3
from botocore.exceptions import ClientError
import os
from dotenv import load_dotenv
# Load environment variables from a .env file
load_dotenv()
# Retrieve AWS Access Key ID from environment variables
aws_access_key_id = os.environ.get("AWS_ACCESS_KEY_ID")
# Retrieve AWS Secret Access Key from environment variables
aws_secret_access_key = os.environ.get("AWS_SECRET_ACCESS_KEY")

# Create an S3 resource object
s3_resource = boto3.resource(
    "s3",
    aws_access_key_id=aws_access_key_id,
    aws_secret_access_key=aws_secret_access_key
)

# Define the bucket name
BUCKET_NAME = "my-first-bucket-vaniadev-test-73" # Replace with your desired bucket name
REGION = "us-east-1"

def create_bucket(bucket_name: str, region: str) -> None:
    """
    Creates an S3 bucket in the specified region.

    Args:
        bucket_name: The name of the bucket to create.
        region: The AWS region where the bucket will be created.
    """
    try:
        if region == "us-east-1":
            # us-east-1 does NOT accept a LocationConstraint
            s3_resource.create_bucket(Bucket=bucket_name)
        else:
            s3_resource.create_bucket(
                Bucket=bucket_name,
                CreateBucketConfiguration={"LocationConstraint": region},
            )
        print(f"✅ Bucket '{bucket_name}' created successfully in '{region}'.")

    except ClientError as e:
        error_code = e.response["Error"]["Code"]

        if error_code == "BucketAlreadyOwnedByYou":
            print(f"ℹ️  Bucket '{bucket_name}' already exists and is owned by you.")
        elif error_code == "BucketAlreadyExists":
            print(f"❌ Bucket '{bucket_name}' already exists and is owned by another account. Choose a different name.")
        elif error_code == "InvalidBucketName":
            print(f"❌ '{bucket_name}' is not a valid bucket name. Use lowercase letters, numbers, and hyphens only.")
        elif error_code in ("InvalidAccessKeyId", "SignatureDoesNotMatch"):
            print("❌ Invalid AWS credentials. Check your AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY.")
        else:
            print(f"❌ Unexpected error creating bucket '{bucket_name}': {e}")


if __name__ == "__main__":
    create_bucket(BUCKET_NAME, REGION)
