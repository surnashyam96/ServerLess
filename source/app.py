import json

# import requests


def lambda_handler(event, context):

    input = event
    print(event)
    print("naresh has the capacity to do whatever")

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "hello world",
            # "location": ip.text.replace("\n", "")
        }),
    }
