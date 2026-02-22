import time
import pdfplumber
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- CONFIGURATION ---
student_data = []
file_path = "StudentReceipt.pdf"
url = "https://erp.aktu.ac.in/webpages/oneview/oneview.aspx?"

# --- STEP 1: EXTRACT DATA FROM PDF (Aapka kal wala logic) ---
with pdfplumber.open(file_path) as pdf:
    page = pdf.pages[0]
    table = page.extract_table()
    
    if table:
        for row in table[1:5]: 
            if row[1] and row[4]:
                student_data.append({
                    "enrollment": str(row[1]).strip(), 
                    "dob": str(row[4]).strip()
                })

# --- STEP 2: BROWSER SETUP ---
options = webdriver.ChromeOptions()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument('--start-maximized') # maximize window
options.add_argument('--log-level=3') # Only show Fatal Errors
driver = webdriver.Chrome(options=options)

# --- STEP 3: AUTOMATION PROCESS ---
try:
    for student in student_data:
        try:
            driver.get(url)
            wait = WebDriverWait(driver, 20)

            # Fill Enrollment (Roll No)
            roll_box = wait.until(EC.presence_of_element_located((By.ID, "txtRollNo")))
            roll_box.send_keys(student["enrollment"])
            driver.find_element(By.ID, "btnProceed").click()
            print(f"Enrollment: {student['enrollment']} entered.")

            # Fill Date of Birth
            time.sleep(2)
            driver.execute_script(f'document.getElementById("txtDOB").value="{student["dob"]}";')
            print(f"DOB: {student['dob']} entered.")

            # Manual Captcha Break
            print("\n👉 ACTION: Please solve the CAPTCHA in the browser.")
            while True:
                captcha_response = driver.execute_script('return document.getElementById("g-recaptcha-response").value;')
                if captcha_response:
                    print("✅ Captcha solved!")
                    break
                time.sleep(2)

            # Search
            driver.find_element(By.ID, "btnSearch").click()
            print("Loading result... waiting 15 seconds.")
            time.sleep(15)

        except Exception as e:
            print(f"Error processing {student['enrollment']}: {e}")

finally:
    driver.quit()
    print("Process finished.")