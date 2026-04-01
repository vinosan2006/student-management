class Singleton:
    _instance = None   # class variable

    def __new__(cls):
        if cls._instance is None:
            print("Creating a new instance")
            cls._instance = super(Singleton, cls).__new__(cls)
        return cls._instance


# Creating objects
obj1 = Singleton()
obj2 = Singleton()

# Checking if both objects are the same
print(obj1 is obj2)