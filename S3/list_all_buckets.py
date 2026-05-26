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

# Create an S3 client object
s3_client = boto3.client(
    "s3",
    aws_access_key_id=aws_access_key_id,
    aws_secret_access_key=aws_secret_access_key,
    region_name="us-east-1",
)


def list_buckets() -> None:
    """
    Lists all S3 buckets accessible with the provided AWS credentials,
    including each bucket's name and creation date.
    """
    try:
        # Call the S3 client to list all available buckets
        response = s3_client.list_buckets()
        # Extract the list of buckets from the response dictionary
        buckets = response.get("Buckets", [])

        if not buckets:
            # Print a message if no buckets are found
            print("ℹ️  No S3 buckets found in your account.")
            return

        # Print the header showing the total number of buckets
        print(f"🪣  Your S3 Buckets ({len(buckets)} total):\n")
        for bucket in buckets:
            # Format the creation date for readable output
            created_on = bucket["CreationDate"].strftime("%Y-%m-%d %H:%M:%S")
            # Print the bucket name and its creation date
            print(f"  - {bucket['Name']} | Created: {created_on}")

    except ClientError as e:
        # Handle AWS client errors (e.g., authentication issues, permission denied)
        error_code = e.response["Error"]["Code"]

        if error_code in ("InvalidAccessKeyId", "SignatureDoesNotMatch"):
            # Specific message for incorrect credentials
            print("❌ Invalid AWS credentials. Check your AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY.")
        elif error_code == "AccessDenied":
            # Specific message for insufficient permissions
            print("❌ Access denied. Make sure your IAM user has s3:ListAllMyBuckets permissions.")
        else:
            # Catch all other unexpected client errors
            print(f"❌ Unexpected error: {e}")


if __name__ == "__main__":
    # Execute the function when the script is run directly
    list_buckets()
