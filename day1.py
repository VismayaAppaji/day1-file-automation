def read_file():
    with open("input.txt","r") as infile:
        content=infile.read()
    processed_content=content.upper()
    with open("output.txt","w") as outfile:
        outfile.write(processed_content)
    print("File process successfully")
read_file()
