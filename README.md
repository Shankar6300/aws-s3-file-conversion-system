AWS S3 File Conversion System

A cloud-native serverless pipeline that automatically converts CSV files to JSON using AWS S3, AWS Lambda, IAM, CloudWatch, and Python.

🚀 Features

Automatic CSV → JSON conversion

Triggered by S3 event notifications

Serverless → no servers to manage

IAM-secured execution

Real-time logs via CloudWatch

🛠️ Architecture

Upload CSV to source bucket

S3 triggers Lambda

Lambda converts CSV → JSON

Output JSON stored in destination bucket

CloudWatch logs the process

📄 Documentation

See the full project documentation:
AWS-S3-File-Conversion-System-Documentation.pdf

🧑‍💻 Technologies

AWS S3, Lambda, IAM, CloudWatch, Python (boto3)
