import boto3
from PyPDF2 import PdfReader
import io

def extract_text_from_s3(bucket_name, object_key):
    """
    Extract raw text from a PDF stored in AWS S3 (without saving locally).
    """
    # Create S3 client
    s3 = boto3.client("s3")

    # Get file object from S3
    response = s3.get_object(Bucket='customer-activity1', Key='customers/Sayak_Das_Resume_2.pdf')
    file_stream = io.BytesIO(response["Body"].read())

    # Read PDF directly from memory
    reader = PdfReader(file_stream)
    text_content = []
    for page in reader.pages:
        text_content.append(page.extract_text() or "")

    return "\n".join(text_content)
