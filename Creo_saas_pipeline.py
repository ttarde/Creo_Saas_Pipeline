import requests
import re

# Jenkins console URL
url = "http://gdqa-jen01.ptcnet.ptc.com:8080/job/Creo_Saas_Pipeline_QA/3767/consoleText"

# Jenkins credentials
username = "ttarde"
password = "Vaish@2003"

# Fetch console output
response = requests.get(url, auth=(username, password))

if response.status_code == 200:
    response_text = response.text

    def safe_search(pattern, text):
        match = re.search(pattern, text)
        return match.group(1) if match else "Not found"

    stack = safe_search(r"STACK is\s*:\s*(\w+)", response_text)
    portal_url = safe_search(r"URL is\s*:\s*(https?://[^\s]+)", response_text)
    organization = safe_search(r"Name of the Organization is\s*:\s*(.*)", response_text)
    user = safe_search(r"User is\s*:\s*(.*)", response_text)
    test_start = safe_search(r"Test run started at\s*:\s*(.*)", response_text)
    total_tests = safe_search(r"Total tests\s+(\d+)", response_text)
    passed_tests = safe_search(r"Passed tests\s+(\d+)", response_text)
    failed_tests = safe_search(r"Failed tests\s+(\d+)", response_text)
    skipped_tests = safe_search(r"Skipped tests\s+(\d+)", response_text)

    failed_test_pattern = re.compile(r"(Test[^\s]+\.test\.ts)\s+1")
    failed_tests_list = failed_test_pattern.findall(response_text)

    summary = [
        "===================================================",
        f"STACK is : {stack}",
        f"URL is   : {portal_url}",
        "===================================================",
        f"Name of the Organization is : {organization}",
        f"User is : {user}",
        f"Test run started at : {test_start}",
        "===================================================",
        f"Total tests         {total_tests}",
        f"Passed tests        {passed_tests}",
        f"Failed tests        {failed_tests}",
        f"Skipped tests       {skipped_tests}",
        "==========================================================",
        "Failed Test Cases:",
        "=========================================================="
    ]

    summary.extend(failed_tests_list if failed_tests_list else ["None"])

    with open("summary.txt", "w") as f:
        f.write("\n".join(summary))

    print("✅ Summary written to summary.txt")

else:
    print(f"❌ Failed to fetch console output. Status code: {response.status_code}")
