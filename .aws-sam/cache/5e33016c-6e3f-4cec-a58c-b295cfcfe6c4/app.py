import json
import boto3

# import requests
def upload_data_s3(client,bucket_name,object_name,data):
    json_data=json.dumps(data)
    client.put_object(Bucket=bucket_name,Key=object_name,Body=json_data)

def bucket_create(client,bucket_name):
    client.create_bucket(Bucket=bucket_name)


def lambda_handler(event, context):
    bucket_name1 = 'mohan2026etltempo'
    if event['httpMethod'] == 'POST':
        client=boto3.client('s3')
        # print(event)
        body=json.loads(event['body'])
        bucket_name=body['bucket_name']
        object_name=body['object_name']
        data=body['data']

        upload_data_s3(client,bucket_name,object_name,data)
        bucket_create(client,bucket_name1)

        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "hello world",
                # "location": ip.text.replace("\n", "")
            }),
        }
    else:
        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "hello world",
                # "location": ip.text.replace("\n", "")
            }),
        }
