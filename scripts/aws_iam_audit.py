import boto3

iam = boto3.client('iam')

print("\n=== IAM Users ===\n")

users = iam.list_users()['Users']

for user in users:
    print(f"User: {user['UserName']}")
    print(f"Created: {user['CreateDate']}")
    print("-" * 40)