import os
from azure.identity import DefaultAzureCredential
from azure.mgmt.apimanagement import ApiManagementClient

# Authenticate using DefaultAzureCredential
credential = DefaultAzureCredential()
subscription_id = os.environ["AZURE_SUBSCRIPTION_ID"]

# Initialize the API Management client
apim_client = ApiManagementClient(credential, subscription_id)

# Define resource group and APIM service details
RESOURCE_GROUP_NAME = "FAPI-Resource-Group"
APIM_SERVICE_NAME = "MyFapiService"
LOCATION = "eastus2"

# Create or update an API Management service instance
poller = apim_client.api_management_service.begin_create_or_update(
   RESOURCE_GROUP_NAME,
   APIM_SERVICE_NAME,
   {
       "location": LOCATION,
       "publisher_email": "admin@example.com",
       "publisher_name": "Admin",
       "sku": {"name": "Developer", "capacity": 1},
   },
)

result = poller.result()
print(f"API Management service '{result.name}' created successfully in {result.location}.")