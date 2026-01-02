class Staff:

    def __init__(self):
        print("Staff object initialized")

    def __del__(self):
        print("Staff object destroyed")


emp = Staff()
del emp
