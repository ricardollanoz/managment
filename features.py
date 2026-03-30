import csv

def data_register(storage):
    
    id = valid_positive_number("\nEstudent ID: ")
    
    
    for specificid in storage: #not enter same id
        existe = True
        while existe:
            if specificid['id'] != id:
                existe = False
                break
            else:
                print("The student id already exists in system")
                id = valid_positive_number("\nEnter the student id: ")
                
        

    student_name = valid_text("Student name:  ").upper()
    age_student = valid_positive_number("Age: ")
    curse = valid_text("Enter the curse [a, b, c, d, e]: ").upper()
    state = valid_text("Enter (Active/Inactive): ").upper()
    

    student= {
        'id': id,
        'name': student_name,
        'age': age_student,
        'curse': curse,
        'state': state
    }
    storage.append(student)
    print("Student added successfully")

def search_student(storage):
    search_student = valid_positive_number("student id: ")
    found = False
    for student in storage:
        if student['id'] == search_student:
            print(f"Student name: {student['name']}")
            print(f"Age: {student['age']}")
            print(f"Curse: {student['curse']}")
            print(f"State: {student['state']}")
            found = True
            break
        
    if not found:
        print(f"Student ID '{search_student}' were not found")
    
def update_record(storage):
    update_student = valid_positive_number("student id: ")
    found = False
    for student in storage:
        if student['id'] == update_student: 
            new_student_name = valid_text("Enter the student name: ").upper()
            new_age_student = valid_positive_number("Enter the age of student: ")
            new_curse = valid_text("Enter the curse [a, b, c, d, e]: ").upper()
            new_state = valid_text("Enter (Active/Inactive): ").upper()
            student['name'] = new_student_name
            student['age'] = new_age_student
            student['curse'] = new_curse
            student['state'] = new_state

            print("\nStudent information updated successfully ")
            found = True
            break
    if not found:
        print(f"\nStudent ID '{update_student}' was not found\n")

def delete_record(storage):
    delete_student = valid_positive_number("student id: ")
    found= False
    for student in storage:
        if student['id'] == delete_student:
            storage.remove(student)
            print("Student information deleted successfully")
            found = True
            break
    if not found:
        print(f"\nStudent ID '{delete_student}' was not found\n")

#VALIDATIONS
#function to allow only letters and not empty space
def valid_text(message):
    validate = True
    while validate:
        text = input(message).strip()
        
        # Verify if text has only alphabet
        if text.replace(" ", "").isalpha():
            validate = False
        
        else:
             print("ERROR! Name must only contain letters")
    return text

#This function is used to verify that a number cannot be negative
def valid_positive_number(message):
    validate = True
    while validate:
        try:
            number = int(input(message).strip())
            if  number <= 0:
                 print("\n The number can't be negative")
            else:
                 validate=False 
            return number
        
        except ValueError:
                print("\nValue invalid, only enter numbers")



#PERSISTENCY FUNCTIONS TO SAVE AND LOAD

def save_csv(storage, path, include_header=True):

    with open(path, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)

        if include_header: #write in csv 5 header
            writer.writerow(['id', 'name', 'age', 'curse', 'state'])

        for data in storage:
            writer.writerow([
                data['id'],
                data['name'],
                data['age'],
                data['curse'],
                data['state']
            ])

    print(f"Inventory stored in: {path}")

    

def load_csv(path,storage):
   

    try:
        with open(path, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                #traansform data
                id = int(row['id'])
                name = str(row['name'])
                age = int(row['age'])
                curse = str(row['curse'])
                state = str(row['state'])
                storage.append({
                    'id': id,
                    'name': name,
                    'age': age,
                    'curse': curse,
                    'state': state
                    })
            

    except ValueError:
                 

        print(f"File uploaded successfully")
        return storage

    






