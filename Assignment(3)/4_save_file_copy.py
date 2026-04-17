'''
Description: Copies content from a source file to a destination file with strict error checking for file existence.
'''

def copy_file():
    try:
        infile = input("Enter input file name: ")
        outfile = input("Enter output file name: ")

        # Check if output file already exists
        with open(outfile, "r"):
            print("Error: Output file already exists!")
            return

    except FileNotFoundError:
        pass

    try:
        # Open input file
        with open(infile, "r") as f1:
            data = f1.read()

        # Write to output file
        with open(outfile, "w") as f2:
            f2.write(data)

        print("File copied successfully!")

    except FileNotFoundError:
        print("Error: Input file does not exist!")


copy_file()