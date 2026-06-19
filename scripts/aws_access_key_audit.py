import boto3

iam = boto3.client('iam')

users = iam.list_users()['Users']

for user in users:
    keys = iam.list_access_keys(
        UserName=user['UserName']
    )['AccessKeyMetadata']

    for key in keys:
        print(f"User: {user['UserName']}")
        print(f"Access Key: {key['AccessKeyId']}")
        print(f"Status: {key['Status']}")
        print(f"Created: {key['CreateDate']}")
        print("-" * 50)