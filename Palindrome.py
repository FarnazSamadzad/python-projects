# Define a function to check if a string is a palindrome
def palindrome(s):
    # Convert the input string to lowercase to make the check case-insensitive
    s = s.lower()
    
    # Create a list to store only alphanumeric characters from the input string
    t = []
    for i in range(len(s)):
        # Check if the character is alphanumeric (letters or digits)
        if s[i].isalnum() == True:
            # Append valid characters to the list
            t.append(s[i])
    
    # Create a reversed copy of the filtered list
    r = t[::-1]
    
    # Compare the list with its reversed version element by element
    for i in range(len(t)):
        # If any character doesn't match, the string is not a palindrome
        if r[i] != t[i]:
            return False
    else:
        # If all characters match, the string is a palindrome
        return True

# Get input from the user and check if it is a palindrome
x = palindrome(input("enter x: "))
