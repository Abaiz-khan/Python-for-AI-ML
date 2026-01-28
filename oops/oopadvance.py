# in this example, we define a class to hold configuration for an API client

class APIConfig:
    def __init__(self,api_key,model="gpt-3.5-turbo", max_tokens=100):
        self.api_key = api_key
        self.model = model
        self.max_tokens = max_tokens
        self.base_url = "https://api.example.com/v1/"

dev_config = APIConfig("sk-dev-key", max_tokens=50)

prod_config = APIConfig("sk-prod-key", model="gpt-4", max_tokens=1000)

print(dev_config.model)
print(prod_config.max_tokens)

# adding methods to the functions
class DataValidator:
    def __init__(self):
        self.errors = []
    
    # method to validate email format @

    def validate_email(self, email):
        if "@" not in email:
            self.errors.append(f"Invalid email: {email}")
            return False
        else:
            print("Email is valid")
            return True
    
    def validate_age(self, age):
        if age < 0 or age > 120:
            self.errors.append(f"Invalid age: {age}")
            return False
        return True
    
    def get_errors(self):
        return self.errors

validator = DataValidator()
validator.validate_email("test@example.com")
validator.validate_age(150)
print(validator.get_errors())