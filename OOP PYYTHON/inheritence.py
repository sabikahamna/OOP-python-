#inheritence ke indr srf public

# class father():
#     def __init__(self):
#         self.eye_color ="Green"
#         class child():
#             def __init__(self):                 #child can do multiple value store
#                 self.name = "yaman"
# f = father()
# c = child()        

# print("father i color:(f.eye_color)") 
# print ( "child.name:(f.child_name)")     


class Father:
    def __init__(self):
        self.eye_color = "Green"

class Child(Father):  # Inherit from Father
    def __init__(self):
        super().__init__()  # Call Father's constructor
        self.name = "Yaman"

# Object banate hain
f = Father()
c = Child()

# Output
print("Father eye color:", f.eye_color)
print("Child name:", c.name)
print("Child eye color (from father):", c.eye_color)
