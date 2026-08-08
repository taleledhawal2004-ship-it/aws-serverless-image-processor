import json
import urllib.parse
import boto3

s3 = boto3.client('s3')

# Output bucket name
OUTPUT_BUCKET = 'dhaval-image-output-2026'

def lambda_handler(event, context):
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = urllib.parse.unquote_plus(event['Records'][0]['s3']['object']['key'], encoding='utf-8')
    
    try:
        print(f"Processing image {key} from bucket {bucket}...")
        
        # Read Original Image/Document
        response = s3.get_object(Bucket=bucket, Key=key)
        image_content = response['Body'].read()
        
        # Save Processed Copy to Output Bucket
        output_key = f"processed-{key}"
        s3.put_object(
            Bucket=OUTPUT_BUCKET,
            Key=output_key,
            Body=image_content,
            ContentType=response.get('ContentType', 'image/jpeg')
        )
        
        print(f"Successfully processed and uploaded to {OUTPUT_BUCKET}/{output_key}")
        
        return {
            'statusCode': 200,
            'body': json.dumps('Image processing successful!')
        }
    except Exception as e:
        print(e)
        print(f'Error getting object {key} from bucket {bucket}.')
        raise e