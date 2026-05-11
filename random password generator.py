#PR ADARSH
#OASIS INFOBYTE INTERNSHIP
#PYTHON PROGRAMMING - TASK - 3
import random
import string

def generate_password(length,use_letters,use_numbers,use_symbols):
    characters=""
    
    if use_letters=='y':
        characters+=string.ascii_letters
    if use_numbers=='y':
        characters+=string.digits
    if use_symbols=='y':
        characters+=string.punctuation
    
    if not characters:
        return None
    
    password=""
    for _ in range(length):
        password+=random.choice(characters)
        
    return password

def main():
    print("=== Password Generator ===")
    length=int(input("Enter Password Length: "))
    use_letters=input("Include letters? (y/n): ").lower()
    use_numbers=input("Include numbers? (y/n): ").lower()
    use_symbols=input("Include symbols? (y/n): ").lower()
    
    password=generate_password(length,use_letters,use_numbers,use_symbols)
    
    if password is None:
        print("Error: Select at least one character type.")
    else:
        print("Generated Password:",password)
        
if __name__=="__main__":
    main()