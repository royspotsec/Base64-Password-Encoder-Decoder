import base64
import time
while True:
    print("--------Cyberport password manager----------\n")
    print("1# Encrypt your password")
    print("2# Decrypt your password")
    print("3# Exit")

    user_choice=input("Choose an option:")

    def password_encrypt(password):
        encrypted_password=base64.b64encode(password.encode()).decode()
        print("Your password is: {}".format(encrypted_password))

    def password_decrypt(encrypted_password):
        encrypted_password=base64.b64decode(encrypted_password).decode()
        print (f"Your password is {encrypted_password} ")
    if user_choice=="1":
        user_pass= input("Enter your password:")
        time.sleep(1)

        password_encrypt(user_pass)
        print("Thank you for using cyberport plz wait !!")
        print(f"your encrypted password is: {password_encrypt(user_pass)}")
    elif user_choice=="2":
        print("Thank you for using cyberport plz wait !!")
        user_encrypted=input("Enter your encrypted password:\n")
        time.sleep(1)
        password_decrypt(user_encrypted)
        print("Thank you for using cyberport!!")
    elif user_choice=="3":
        break
    else :
        print("Invalid choice, please try again.")


