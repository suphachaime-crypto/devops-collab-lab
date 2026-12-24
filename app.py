
APP_NAME = "DevOps Collaboration Lab"
VERSION = "1.0.0"

def get_welcome_message() :
    return "Welcome to our team project!"

def auth_user():
    return "Authentication completed!"

    
if __name__ == "__main__":
    print(f"{APP_NAME} V{VERSION}: {get_welcome_message()}")