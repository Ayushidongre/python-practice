#Find the Datatype of User Input
value = input("Enter any value: ")

try:
    int(value)
    print("Datatype: Integer")
except ValueError:
    try:
        float(value)
        print("Datatype: Float")
    except ValueError:
        if value.lower() == "true" or value.lower() == "false":
            print("Datatype: Boolean")
        else:
            print("Datatype: String")