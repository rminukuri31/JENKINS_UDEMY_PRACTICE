#Python String Practice Question
#Given the string:text = "DevOps Automation and SRE automation"
#Write a Python program to:Print the length of the string, Convert the string to uppercase,lowercase
#Count how many times the word "automation" appears in the string (case-insensitive)
text = "DevOps Automation and SRE automationiii"
# Print the length of the string
print("Length of the string:", len(text))
# Convert the string to uppercase
uppercase_text = text.upper()
print("Uppercase:", uppercase_text)
# Convert the string to lowercase
lowercase_text = text.lower()
print("Lowercase:", lowercase_text)     
# Count how many times the word "automation" appears in the string (case-insensitive)
count_no=text.lower().count("automation")
print("count of automation",count_no)
#replace the word "DevOps" with "DevSecOps" in the string
replaced_text = text.replace("DevOps", "DevSecOps")
print("The updated text is",replaced_text)
#count no of a in text
count_of_a =0
for ch in text:
    if ch=='a':
          count_of_a+=1
print("The letter a occured in test for",count_of_a)
count_of_i=text.count("i")
print("The i occured for ",count_of_i)