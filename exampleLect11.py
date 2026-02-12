class Account:

    def __init__(self, username, password):
        self.username = username
        self._password = password
        
    @property
    def password(self):
        return self._password

    @password.setter
    def password(self, new_password):
        self._password = new_password
        
    def update_password(self, new_password):
        self._password = new_password
            
def test_account():
    account = Account("Ali", "P4ssw0rd")
    account.update_password("1234")
    
test_account()
