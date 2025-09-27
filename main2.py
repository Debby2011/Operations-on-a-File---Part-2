new_file=open("myFile.txt","x")
new_file.close()

import os
if os.path.exists("myFile.txt"):
    print("File exist")
else:
    print("file does not exist")
