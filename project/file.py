file = open('youtube.txt','w')

try:
    file.write('Hello, this is a test file for YouTube.')
finally:
    file.close()

    
# the upper thing can be done in another way , here we dont have to manually close the file

with open('youtube.txt','w') as file :
    file.write("Pythonn")