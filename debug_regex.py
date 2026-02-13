import re

line_to_check = '    result = os.popen(command).read()'
pattern_string = "os\\.popen"
pattern = re.compile(pattern_string, re.IGNORECASE)

match = pattern.search(line_to_check)

if match:
    print("SUCCESS: Regex matched!")
else:
    print("FAILURE: Regex did not match.")
