with open ("codingal.txt","r") as file:
    print(file.readline())

with open("codingal.txt","a") as file:
    file.write("My name is Deborah, I am 22 and I go to Cambridge university.")    
    
with open ("codingal.txt","r") as file:
    print(file.read()) 