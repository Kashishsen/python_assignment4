try:
    #open the file in read mode
    with open("sample.txt","r")as file:
        print("Reading file content:")
        # Read and print file lien by line
        for line_no, line in enumerate(file,start=1):
            print(f"line{line_no}:{line.strip()}")
except FileNotFoundError:
    print("Error:The file 'sample.text' was not found.")            