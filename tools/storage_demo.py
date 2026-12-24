"""Cloud object storage demo (S3 API). Needs: pip install boto3
Usage: python storage_demo.py          (full demo)
       python storage_demo.py --list   (list what is stored)"""
import sys
import boto3
from botocore.config import Config

BUCKET = "cado-finance-data"
s3 = boto3.client(
    "s3", endpoint_url="http://localhost:8333",
    aws_access_key_id="cadoadmin",
    aws_secret_access_key="cadosecret123",
    region_name="us-east-1",
    config=Config(signature_version="s3v4",
                  s3={"addressing_style": "path"}))


def show():
    print("\nObjects in", BUCKET)
    r = s3.list_object_versions(Bucket=BUCKET)
    for v in r.get("Versions", []):
        flag = "LATEST" if v["IsLatest"] else "older "
        print(f"  {flag} {v['Key']}  ({v['Size']} bytes)")


def main():
    if "--list" in sys.argv:
        return show()
    print("1. Creating bucket and turning on versioning")
    try:
        s3.create_bucket(Bucket=BUCKET)
    except Exception as e:
        print("   (bucket exists or:", type(e).__name__ + ")")
    s3.put_bucket_versioning(
        Bucket=BUCKET, VersioningConfiguration={"Status": "Enabled"})

    tags = "classification=internal&owner=finance&retention=7y"
    print("2. Uploading financial files with a naming standard")
    files = {
        "data/trial_balance_Q3.csv": "finance/2026/Q3/trial_balance.csv",
        "data/expense_report_Sep.csv": "finance/2026/09/expenses.csv",
        "data/transactions.csv": "finance/2026/Q3/transactions.csv",
    }
    for src, key in files.items():
        s3.upload_file(src, BUCKET, key)
        s3.put_object_tagging(Bucket=BUCKET, Key=key, Tagging={
            "TagSet": [{"Key": k, "Value": v} for k, v in
                       (t.split("=") for t in tags.split("&"))]})
        print("   uploaded", key)

    print("3. A correction arrives: upload a new version of one file")
    body = open("data/trial_balance_Q3.csv").read()
    body = body.replace("Utilities Expense,Expense,250000",
                        "Utilities Expense,Expense,260000")
    s3.put_object(Bucket=BUCKET, Key=files["data/trial_balance_Q3.csv"],
                  Body=body.encode())
    show()

    print("\n4. Tags on the trial balance (governance metadata)")
    t = s3.get_object_tagging(
        Bucket=BUCKET, Key="finance/2026/Q3/trial_balance.csv")
    for x in t["TagSet"]:
        print("  ", x["Key"], "=", x["Value"])

    print("\n5. Time-limited share link (valid 5 minutes)")
    print(s3.generate_presigned_url(
        "get_object", ExpiresIn=300,
        Params={"Bucket": BUCKET,
                "Key": "finance/2026/09/expenses.csv"}))

    print("\n6. Lifecycle rule (optional feature)")
    try:
        s3.put_bucket_lifecycle_configuration(
            Bucket=BUCKET, LifecycleConfiguration={"Rules": [{
                "ID": "expire-old-versions", "Status": "Enabled",
                "Filter": {"Prefix": "finance/"},
                "NoncurrentVersionExpiration": {"NoncurrentDays": 365}}]})
        print("   rule saved: old versions expire after 365 days")
    except Exception as e:
        print("   not supported by this build:", type(e).__name__)


main()
