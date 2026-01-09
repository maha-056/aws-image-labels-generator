import boto3

# S3 details
bucket_name = "image-labels-generator-maha"
image_name = "laptop.jpg"

# Create Rekognition client
rekognition = boto3.client(
    'rekognition',
    region_name='ap-south-1'
)

# Call Rekognition to detect labels
response = rekognition.detect_labels(
    Image={
        'S3Object': {
            'Bucket': bucket_name,
            'Name': image_name
        }
    },
    MaxLabels=10,
    MinConfidence=75
)

# Print output
print("Detected labels:\n")

for label in response['Labels']:
    print(f"{label['Name']} : {label['Confidence']:.2f}%")
