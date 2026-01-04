text=input("enter text to write to the file:")
with open("output.txt","w") as file:
    file.write(text+"\n")
print("data succesfully written to output.txt")
additional_text=input("enter additional text to append:")
with open("output.txt","a") as file:
    file.write(additional_text+"\n")
print("data successfullt appended.")
print("\nfinal content of the output.txt:")
with open("output.txt","r") as file:
    for line in file:
        print(line.strip())   


          


      








    
        
