import os
import csv

# base folder path
DATASET_PATH = "dataset/student_images"
CSV_FILE = "database/students.csv"


def register_student():
    
    print("\n=====Student Registration =====")

    student_id = input("Enter Student ID: ").strip()
    student_name = input("Enter Student Name: ").strip()


    
    if not student_id or not student_name:
        print("ID and Name cannot be empty")
        return
    
    
    folder_name = f"{student_id}_{student_name}"
    
    student_folder = os.path.join(DATASET_PATH,folder_name)


    os.makedirs(student_folder,exist_ok=True)

    
    file_exits = os.path.isfile(CSV_FILE)

    with open(CSV_FILE,mode="a",newline="")as file:
        writer = csv.writer(file)

        
        if not file_exits or os.path.getsize(CSV_FILE) == 0:
            
            writer.writerow(["student_id","name"])
        
        
        
        writer.writerow([student_id,student_name])
        
        print("\n Student Registered Successfully!")
        
        print(f"Folder Created: {student_folder}")

# Run program
if __name__ =="__main__":
    register_student()



