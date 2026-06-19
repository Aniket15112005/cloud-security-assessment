import boto3

ec2 = boto3.client('ec2')

groups = ec2.describe_security_groups()

for sg in groups['SecurityGroups']:
    print(f"\nSecurity Group: {sg['GroupName']}")

    for rule in sg['IpPermissions']:
        for ip in rule.get('IpRanges', []):
            if ip.get('CidrIp') == '0.0.0.0/0':
                print("WARNING: Open to Internet")