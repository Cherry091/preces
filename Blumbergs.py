from abc import ABC, abstractmethod

class Notification(ABC):
    def __init__(self, email=None, number=None, ID=None):
        self.email = email
        self.number = number
        self.ID = ID
        
    @abstractmethod
    def send(self):
        pass

class Email(Notification):
    def __init__(self, email):
        super().__init__(email=email) 
    def send(self):
        print(f"Sending Email notification to {self.email}")

class SMS(Notification):
    def __init__(self, number):
        super().__init__(number=number)
    def send(self):
        print(f"Sending SMS notification to {self.number}")

class Push(Notification):
    def __init__(self, ID):
        super().__init__(ID=ID)
    def send(self):
        print(f"Sending Push notification to {self.ID}")


Notification1 = Email("mariuss.blumbergs@vidusskolalielvarde.lv")
Notification1.send()

Notification2 = SMS("2345123")
Notification2.send()

Notification3 = Push("ID123")
Notification3.send()
