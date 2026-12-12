AWS Event-Driven Email Notification System

Project Overview

An automated welcome email notification system built using AWS services. Whenever a new user registers in Amazon DynamoDB, the system automatically sends a welcome email using Amazon SES.

Architecture

DynamoDB → DynamoDB Streams → EventBridge Pipes → Amazon SQS → AWS Lambda → Amazon SES

AWS Services Used

- Amazon DynamoDB
- DynamoDB Streams
- Amazon EventBridge Pipes
- Amazon SQS
- AWS Lambda
- Amazon SES
- Amazon CloudWatch

Programming Language

- Python 3.12

Workflow

1. A new user record is created in DynamoDB.
2. DynamoDB Streams captures the new record.
3. EventBridge Pipes transfers the event to SQS.
4. SQS triggers the Lambda function.
5. Lambda processes the user details.
6. Amazon SES sends an automated welcome email.
7. CloudWatch monitors Lambda execution logs.

Project Outcome

Successfully implemented and tested an event-driven email notification workflow using AWS services.

Author

Sudharsan S.
BCA Graduate | AWS & DevOps
