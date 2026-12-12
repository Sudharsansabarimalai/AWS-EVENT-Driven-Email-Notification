import json
import boto3
import os

# SES Client
ses = boto3.client("ses", region_name="ap-south-1")

# Sender email from Environment Variables
SENDER_EMAIL = os.environ["SENDER_EMAIL"]


def lambda_handler(event, context):

    for record in event.get("Records", []):

        try:
            # Read SQS message
            body = json.loads(record["body"])

            # Check DynamoDB INSERT event
            if body.get("eventName") != "INSERT":
                print("Not a new user registration")
                continue

            # Get DynamoDB new image
            new_image = body["dynamodb"]["NewImage"]

            # Extract user details
            name = new_image["name"]["S"]
            email = new_image["email"]["S"]

            print("User Name:", name)
            print("User Email:", email)

            # Send Welcome Email
            response = ses.send_email(
                Source=SENDER_EMAIL,
                Destination={
                    "ToAddresses": [email]
                },
                Message={
                    "Subject": {
                        "Data": "Welcome to Our Platform!"
                    },
                    "Body": {
                        "Text": {
                            "Data": (
                                f"Hello {name},\n\n"
                                "Welcome to our platform!\n\n"
                                "Your registration was successful.\n\n"
                                "Thank you for joining us!\n\n"
                                "Best Regards,\n"
                                "Team"
                            )
                        }
                    }
                }
            )

            print("SUCCESS: Email sent!")
            print("Message ID:", response["MessageId"])

        except Exception as e:
            print("ERROR:", str(e))
            raise

    return {
        "statusCode": 200,
        "body": "Welcome email process completed"
    }
