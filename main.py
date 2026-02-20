import pdfplumber

file_path = "StudentReceipt.pdf" # File name

with pdfplumber.open(file_path) as pdf:
    # Extracting data from the first page
    page = pdf.pages[0]
    table = page.extract_table()
    
    if table:
        # Iterating through table rows
        for row in table[1:5]: # First 5 rows
            enrollment = row[1] # According to image 2nd column
            dob = row[4]        # According to image 5th column
            print(f"Enrollment: {enrollment}, DOB: {dob}")