from faker import Faker
fake =Faker()
def generate_fake_courier_body():
    return {
        "login": fake.user_name(),
        "password": fake.password(),
        "firstName": fake.first_name()
    }
class CourierData:
   
    INCOMPLETE_BODY = {
    "password": "asds123",
    "firstName": "John"
    }
    
    INCOMPLETE_LOGIN_BODY = {
    "password": "asds123"    }
    

    WRONG_LOGIN_LOGIN_BODY = {
    "login": "userusersssa",
    "password": "pswd123sa"
    }

    NOT_EXISTENT_LOGIN_BODY = {
    "login": "nonexistent",
    "password": "pswd123sa"
    }
    
    REAL_LOGIN_BODY = { 
    "login": "Nushervon",
    "password": "Sher1987"
    }


class DataForOrderCreate:
    ORDER_BODY1 = {
    "firstName": Faker().first_name(),
    "lastName": Faker().last_name(),
    "address": Faker().address(),
    "metroStation": 4,
    "phone": Faker().phone_number(),
    "rentTime": 5,
    "deliveryDate": "2023-07-30",
    "comment": "Please deliver between 9 AM and 12 PM",
    "color": ["BLACK"]
    }
    ORDER_BODY2 = {
    "firstName": Faker().first_name(),
    "lastName": Faker().last_name(),
    "address": Faker().address(),
    "metroStation": 7,
    "phone": Faker().phone_number(),
    "rentTime": 3,
    "deliveryDate": "2023-08-01",
    "comment": "Leave at the front desk",
    "color": ["GREY"]
    }
    ORDER_BODY3 = {
    "firstName": Faker().first_name(),
    "lastName": Faker().last_name(),
    "address": Faker().address(),
    "metroStation": 1,
    "phone": Faker().phone_number(),
    "rentTime": 1,
    "deliveryDate": "2023-08-05",
    "comment": "Call upon arrival",
    "color": ["BLACK", "GREY"]
    }
    ORDER_BODY4 = {
    "firstName": Faker().first_name(),
    "lastName": Faker().last_name(),
    "address": Faker().address(),
    "metroStation": 10,
    "phone": Faker().phone_number(),
    "rentTime": 7,
    "deliveryDate": "2023-08-10",
    "comment": "Ring the doorbell twice",
    "color": []
    }