import random
import string

def generate_password(length, pattern_type):
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special = string.punctuation
    vowels = "aeiou"
    consonants = "".join(set(lowercase) - set(vowels))

    if pattern_type == 1: 
        all_chars = lowercase + uppercase + digits
        password = ''.join(random.choices(all_chars, k=length))

    elif pattern_type == 2:  
        password = [
            random.choice(lowercase),
            random.choice(uppercase),
            random.choice(digits),
            random.choice(special)
        ]
        if length > 4:
            all_chars = lowercase + uppercase + digits + special
            password += random.choices(all_chars, k=length-4)
        random.shuffle(password)
        password = ''.join(password)

    elif pattern_type == 3:
        password = ""
        for i in range(length):
            if i % 2 == 0:
                password += random.choice(consonants)
            else:
                password += random.choice(vowels)
        if length >= 6:
            password = password[:-2] + random.choice(digits) + random.choice(digits)
    else:
        return " Invalid pattern type!"

    return password

length = int(input("Enter password length: "))
print("Select password pattern:")
print("1. Alphanumeric only")
print("2. Alphanumeric + Special Characters (Strong)")
print("3. Readable / Pronounceable")

pattern_type = int(input("Enter pattern number (1-3): "))
password = generate_password(length, pattern_type)
print("Generated Password:", password)