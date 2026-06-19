from azure.identity import DefaultAzureCredential
from msgraph.core import GraphClient

credential = DefaultAzureCredential()

client = GraphClient(
    credential=credential
)

users = client.get('/users')

for user in users.json()['value']:
    print(user['displayName'])