# 📸 Serverless Automated Image Processing Engine

An event-driven serverless application built on AWS that automatically detects new file uploads in an S3 bucket, processes them using a Python-based AWS Lambda function, and stores the output in a separate S3 destination bucket.

## 🏗️ Architecture Flow
1. *User* uploads an image or document to dhaval-image-input-2026.
2. *S3 Trigger* (s3:ObjectCreated:*) fires an event to **AWS Lambda**.
3. *AWS Lambda* (Python 3.12 runtime) reads the file via boto3.
4. Processed file is stored in dhaval-image-output-2026 with a processed- prefix.
5. All execution details and errors are logged in *Amazon CloudWatch*.

## 🛠️ Tech Stack & Services Used
- *Cloud Provider:* Amazon Web Services (AWS)
- *Compute:* AWS Lambda (Serverless)
- *Storage:* Amazon S3 (Simple Storage Service)
- *Security:* AWS IAM (Identity and Access Management)
- *Monitoring:* AWS CloudWatch
- *Programming Language:* Python 3.12 (boto3 SDK)
