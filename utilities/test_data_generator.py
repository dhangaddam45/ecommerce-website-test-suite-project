from faker import Faker

class TestDataGenerator:
    """Generate test data dynamically"""
    
    def __init__(self):
        self.faker = Faker()
    
    def generate_email(self):
        """Generate random email"""
        return self.faker.email()
    
    def generate_password(self):
        """Generate random password"""
        return self.faker.password(length=12, special_chars=True, digits=True, upper_case=True, lower_case=True)
    
    def generate_first_name(self):
        """Generate random first name"""
        return self.faker.first_name()
    
    def generate_last_name(self):
        """Generate random last name"""
        return self.faker.last_name()
    
    def generate_phone(self):
        """Generate random phone number"""
        return self.faker.phone_number()
    
    def generate_address(self):
        """Generate random address"""
        return self.faker.address()
    
    def generate_city(self):
        """Generate random city"""
        return self.faker.city()
    
    def generate_state(self):
        """Generate random state"""
        return self.faker.state_abbr()
    
    def generate_zipcode(self):
        """Generate random zipcode"""
        return self.faker.zipcode()
    
    def generate_card_number(self):
        """Generate random card number"""
        return self.faker.credit_card_number()
    
    def generate_user_data(self):
        """Generate complete user registration data"""
        return {
            'first_name': self.generate_first_name(),
            'last_name': self.generate_last_name(),
            'email': self.generate_email(),
            'password': self.generate_password(),
            'phone': self.generate_phone(),
            'address': self.generate_address(),
            'city': self.generate_city(),
            'state': self.generate_state(),
            'zipcode': self.generate_zipcode()
        }
