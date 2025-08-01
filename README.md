Event-Based AWS ETL Pipeline

This project automates the ETL process using AWS services: S3, Lambda, Glue, and Athena.

Features
- Triggers on new file uploads to S3 using Lambda
- Uses Glue for transformation and writes output to a processed S3 bucket
- Athena queries processed data for insights

Technologies
- AWS S3
- AWS Lambda (Python)
- AWS Glue (PySpark)
- Amazon Athena
- IAM (Roles & Access Control)

Folder Structure
- `lambda/`: Lambda function code to trigger Glue
- `glue_jobs/`: PySpark script for Glue transformation
- `data/`: Sample data
- `screenshots/`: (Optional) Visuals of AWS services and architecture

How to Use
1. Upload a CSV to the raw S3 bucket
2. Lambda triggers Glue job
3. Processed file appears in output S3 bucket
4. Athena can be used to run SQL queries on it
