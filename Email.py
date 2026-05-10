import re
import os

# Get the directory where this script is saved
script_dir = os.path.dirname(os.path.abspath(__file__))
input_path = os.path.join(script_dir, 'raw_data.txt')
output_path = os.path.join(script_dir, 'cleaned_emails.txt')

def extract_emails(input_file, output_file):
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

    # Check if the file exists before trying to open it
    if not os.path.exists(input_file):
        print(f"Error: Could not find '{input_file}'")
        print(f"Current Directory: {os.getcwd()}")
        return

    with open(input_file, 'r') as f:
        content = f.read()

    emails = list(set(re.findall(email_pattern, content)))

    if emails:
        with open(output_file, 'w') as f_out:
            f_out.write('\n'.join(emails))
        print(f"Done! Created {output_file}")
    else:
        print("No emails found in the file.")

extract_emails(input_path, output_path)