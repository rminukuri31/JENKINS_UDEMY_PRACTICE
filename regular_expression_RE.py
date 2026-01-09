

Example 1: re.match()

import re

pattern = r"hello"
string = "hello world"
result = re.match(pattern, string)

print(result)  # Output: <re.Match object; span=(0, 5), match='hello'>


Example 2: re.search()

import re

pattern = r"world"
string = "hello world"
result = re.search(pattern, string)

if result:
    print(result.group())  # Output: world


Example 3: re.findall()
import re

pattern = r"\d+"  # One or more digits
string = "There are 3 cats, 4 dogs, and 5 birds"
result = re.findall(pattern, string)

print(result)  # Output: ['3', '4', '5']


Example 4: re.sub()

import re

pattern = r"\s+"  # One or more spaces
string = "Python   is    great"
new_string = re.sub(pattern, " ", string)

print(new_string)  # Output: Python is great


Example 5: Email Validation

import re

pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b"
email = "test.email@example.com"

if re.match(pattern, email):
    print("Valid email")
else:
    print("Invalid email")
	
=============
=============

Python regular expression use cases for DevOps:

Regular expressions in Python are commonly used in DevOps for tasks such as parsing log files, validating input data, searching and replacing text in configuration files, and extracting specific information from text.

To search for warning or error logs in a Linux Operating System log file using regular expressions in Python, you can use patterns to capture typical log entries that contain these keywords. Log files (e.g., /var/log/syslog, /var/log/messages, or application-specific logs) often follow a predictable format, including timestamps, severity levels (e.g., INFO, WARNING, ERROR), and messages.

Let's assume you want to search for lines that contain "WARNING" or "ERROR" in a Linux log file.

Step-by-Step Guide:
Open the log file: Read the log file content.
Use regex: Search for log lines containing "WARNING" or "ERROR".
Print matching lines: Display or log the matching lines.

Example Code:

import re

# Regular expression to capture lines with 'WARNING' or 'ERROR'
pattern = r"(WARNING|ERROR)"

# Path to the log file (example)
log_file_path = "/var/log/syslog"

# Open and read the log file
with open(log_file_path, "r") as file:
    for line in file:
        # Search for lines containing 'WARNING' or 'ERROR'
        if re.search(pattern, line):
            print(line.strip())  # Print matching lines without extra spaces
			
Explanation:
Pattern: (WARNING|ERROR) searches for lines containing either "WARNING" or "ERROR".
| is used for "OR" in regular expressions.
Log file: Replace "/var/log/syslog" with the path of the log file you want to search.

Example of log file content:

Sep  5 10:23:56 server_name systemd[1]: Starting Cleanup of Temporary Directories...
Sep  5 10:24:01 server_name kernel: [12345.678] WARNING: CPU temperature high!
Sep  5 10:24:11 server_name kernel: [12345.999] ERROR: Disk failure detected!

Output:

Sep  5 10:24:01 server_name kernel: [12345.678] WARNING: CPU temperature high!
Sep  5 10:24:11 server_name kernel: [12345.999] ERROR: Disk failure detected!
You can extend this by looking for other types of log levels like INFO, DEBUG, CRITICAL, depending on your needs.

