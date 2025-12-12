newvalue = 4
class Notification:
    def __init__(self, name, age, avggrade, classnum):
        self.name = name
        self.__age = age
        self.__avggrade = avggrade
        self.__classnum = classnum
        
    def get_avggrade(self):
        return self.__avggrade
    def get_age(self):
        return self.__age
    def get_classnum(self):
        return self.__classnum
    
    def set_avggrade(self):
        self.__avggrade+=newvalue
        
    