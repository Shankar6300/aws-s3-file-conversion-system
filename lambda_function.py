import json 
import boto3 
import csv 
 
s3_client = boto3.client('s3') 
 
def lambda_handler(event, context): 
    try: 
        bucket = event['Records'][0]['s3']['bucket']['name'] 
        key = event['Records'][0]['s3']['object']['key'] 
 
        response = s3_client.get_object(Bucket=bucket, Key=key) 
        csv_content = response['Body'].read().decode('utf-8').splitlines() 
        csv_reader = csv.DictReader(csv_content) 
        json_data = [row for row in csv_reader] 
 
        output_key = key.replace('.csv', '.json') 
        s3_client.put_object( 
            Bucket='converted-files-123', 
            Key=output_key, 
            Body=json.dumps(json_data, indent=2).encode('utf8') 
        ) 
 
        return {'statusCode': 200, 'body': json.dumps({'message': f'Converted {key} to 
{output_key}'})} 
     
    except Exception as e: 
        return {'statusCode': 500, 'body': json.dumps({'error': str(e)})}
