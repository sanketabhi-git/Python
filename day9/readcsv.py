# Function to read CSV file and print as table
def print_csv_table():
    with open('color_srgb.csv', 'r') as file:
        lines = file.readlines()

    # Split lines into list of fields
    data = [line.strip().split(',') for line in lines]
   

    for row in data:
        for i in row:
            print(i+"|",end="")
        print("\t")
        print("--"*12)
print_csv_table()

