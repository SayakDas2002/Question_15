import pandas as pd
import extract
import transformation
import load

def main():
    
    extracted_data = extract.extract_text_from_s3(bucket_name='customer-activity1', object_key='customers/Sayak_Das_Resume_2.pdf')
    
    
load