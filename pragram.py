import os
from azure.identity import DefaultAzureCredential
from azure.storage.blob import BlobServiceClient

print("Azure Blob Storage exercise\n")

# STEP 1: Create DefaultAzureCredential 
credential = DefaultAzureCredential(
    exclude_environment_credential=True,
    exclude_managed_identity_credential=True
)

# STEP 2: Storage account URL
storage_account_name = "sdkstorageaccountdemo"
account_url = f"https://{storage_account_name}.blob.core.windows.net"

async def process_async():

    # ==============================
    # CREATE A BLOB STORAGE CLIENT
    # ==============================
    print("Creating BlobServiceClient...")
    blob_service_client = BlobServiceClient(
        account_url=account_url,
        credential=credential
    )

    # ==============================
    # CREATE A CONTAINER
    # ==============================
    container_name = "democontainer"
    print(f"Creating container: {container_name}")

    container_client = blob_service_client.get_container_client(container_name)

    try:
        container_client.create_container()
        print("Container created")
    except Exception:
        print("Container already exists")

    # ==============================
    # CREATE A LOCAL FILE
    # ==============================
    local_file_name = "sample.txt"
    print("Creating local file...")

    with open(local_file_name, "w") as file:
        file.write("Hello Azure Blob Storage from Python!")

    # ==============================
    # UPLOAD FILE TO BLOB STORAGE
    # ==============================
    print("Uploading file to blob...")
    blob_client = container_client.get_blob_client(local_file_name)

    with open(local_file_name, "rb") as data:
        blob_client.upload_blob(data, overwrite=True)

    print("Upload completed")

    # ==============================
    # LIST BLOBS IN CONTAINER
    # ==============================
    print("\nListing blobs in container:")
    for blob in container_client.list_blobs():
        print(f" - {blob.name}")

    # ==============================
    # DOWNLOAD BLOB TO LOCAL FILE
    # ==============================
    download_file_name = "downloaded_sample.txt"
    print("\nDownloading blob to local file...")

    with open(download_file_name, "wb") as download_file:
        download_file.write(blob_client.download_blob().readall())

    print("Download completed")

# Run async function
import asyncio
asyncio.run(process_async())

print("\nPress Enter to exit")
input()