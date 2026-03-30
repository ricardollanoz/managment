from features import data_register, search_student, update_record, delete_record, valid_positive_number,save_csv, load_csv

storage = [] #List to store every record
validate = True
print("             WELCOME          ")

while validate:

    print("""===== Students Recording Managment =======
    [1] REGISTER
    [2] SEARCH
    [3] UPDATE
    [4] DELETE
    [5] SAVE CSV
    [6] LOAD CSV
    [7] EXIT
    """)
    option = valid_positive_number("Select option: ")
    
    if option == 1: #option to register student data to the system
        status = "yes"
        while status == "yes":
            data_register(storage)
            status = str(input("Register another student? (yes/no): \n"))
            while status not in ["yes", "no"]:
                print("ERROR! Only enter yes/no to continue")
                status = str(input("Register another student? (yes/no): \n"))
    elif option == 2: #SEARCH STUDENT INFORMATION
        search_student(storage)

    elif option == 3: #update student information
        update_record(storage)
    
    elif option == 4: #delete studen information
        delete_record(storage)
    
    elif option == 5: #save csv file
        path = input("Enter file path: ")
        save_csv(storage, path)
    
    elif option == 6: #load csv
        path = input("Enter file path: ")
        load_csv(path,storage)
        
        print("Data base uploaded")


    elif option ==7:
        print("Exiting of system.........")
        validate = False
    
    else: #when the user enter option different to [1-7]
        print("ERROR! Only enter the options below")
    


        

    
   
    




