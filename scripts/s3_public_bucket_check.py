import boto3

s3 = boto3.client('s3')

buckets = s3.list_buckets()['Buckets']

for bucket in buckets:
    name = bucket['Name']

    try:
        status = s3.get_public_access_block(
            Bucket=name
        )

        print(f"{name}: Public Access Block Enabled")

    except:
        print(f"{name}: Public Access Block NOT Found")