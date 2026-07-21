#Libraries
import numpy as np
Data_File="student.txt"
#Creating the class for students:
class Student:
  def __init__(self, student_id, name, marks):
    self.student_id=student_id
    self.name=name
    self.marks=[float(m) for m in marks]

  #Converting marks list into string
  def to_string(self):
    marks_str=f"{self.marks[0]},{self.marks[1]},{self.marks[2]}"
    return f"{self.student_id},{self.name},{marks_str}\n"

#File Handling
def save_students(students_list):
  file=open(Data_File,"w")
  file.write("ID,Name,Subject1,Subject2,Subject3\n")
  for student in students_list:
    file.write(student.to_string())
  file.close()

def load_student():
  students=[]
  try:
    file=open(Data_File,"r")
    lines=file.readlines()
    file.close()
    if len(lines)<=1:
      return students
    for line in lines[1:]:
      line=line.strip()
      if not line:
        continue
      data=line.split(",")
      student_id=int(data[0])
      name=data[1]
      marks=[float(data[2]), float(data[3]), float(data[4])]
      student=Student(student_id, name, marks)
      students.append(student)
  except FileNotFoundError:
    pass

  return students

#Standard curd operations
def add_Student(Students_list):
  try:
    student_id=int(input("Enter the Student ID: "))
    name=input("Enter the Student Name: ")
    marks=[]
    print("Enter the marks for three subjects: ")
    for i in range(3):
      score=float(input(f"Module {i+1} score:"))
      if score<0 or score>100:
        print("Invalid score. Please enter a score between 0 and 100.")
        score=0.0
      marks.append(score)

    Students_list.append(Student(student_id, name, marks))
    save_students(Students_list)
    print("Student added successfully")
  except ValueError:
    print("Invalid input. Please enter a valid student ID and marks inputs.")

def view_students(students_list):
  if not students_list:
    print("No students found.")
    return
  print("\n------Current Roster------")
  for s in students_list:
    print(f"ID: {s.student_id}, Name: {s.name}, Marks: {s.marks}")

def search_student(students_list):
  try:
    target=int(input("Enter the student ID to search: "))
    for s in students_list:
      if s.student_id==target:
        print(f"Match Found-> Name: {s.name}, Marks: {s.marks}")
        return
    print("No match found.")
  except ValueError:
    print("Invalid input. Please enter a valid student ID.")


# Numpy Analytics:
def analyze_marks(students_list):
  if not students_list:
    print("No students found.")
    return
  matrix=np.array([s.marks for s in students_list])
  print("\n ------ Student Marks Matrix ------")
  print(f"Global Maximum Marks: {np.max(matrix)}")
  print(f"Global Minimum Marks: {np.min(matrix)}")
  means=np.mean(matrix, axis=0)
  stds=np.std(matrix, axis=0)
  print(f"Subject Wise Means: {np.round(means,1)}")
  print(f"Subject Wise Standard Deviations: {np.round(stds,1)}")
  total=np.sum(matrix, axis=1)
  print(f"Highest Student marks is : {np.max(total)}")


#Gracing
def apply_grace(students_list):
  if not students_list:
    print("Matrix is empty.")
    return
  matrix=np.array([s.marks for s in students_list])
  adjust_matrix=matrix+5
  adjust_matrix=np.clip(adjust_matrix, 0, 100)
  for i, s in enumerate(students_list):
    s.marks=adjust_matrix[i].tolist()
  save_students(students_list)
  print("Grace period applied successfully.")

def filter_toppers(students_list):
  if not students_list:
    print("No students found.")
    return
  matrix=np.array([s.marks for s in students_list])
  name=np.array([s.name for s in students_list])
  avg=np.mean(matrix,axis=1)
  top=avg>85.0
  topper=name[top]
  print(f"Toppers in the class are: {topper}")

#calculate the weighted scores
def weighted_scores(students_list):
  if not students_list:
    print("No students found.")
    return
  matrix=np.array([s.marks for s in students_list])
  weights=np.array([0.2, 0.3, 0.5])
  weighted_scores=np.dot(matrix, weights)
  print("\n ------ Weighted Scores ------")
  for i, s in enumerate(students_list):
    print(f"{s.name}: {np.round(weighted_scores[i],2)}")

def generate_random_data(students_list):
    try:
        volume = int(input("Total mock profiles to synthesize? "))
        # Fill a custom shape footprint matrix instantly with random distribution patterns
        mock_grid = np.random.randint(45, 101, size=(volume, 3))

        index_offset = len(students_list) + 1
        for idx in range(volume):
            gen_name = f"SimulatedUser_{index_offset + idx}"
            gen_marks = mock_grid[idx].tolist()
            students_list.append(Student(index_offset + idx, gen_name, gen_marks))

        save_students(students_list)
        print(f"Data engine processed and committed {volume} new simulation profiles.")
    except ValueError:
        print("Numerical entries only.")

# 7. Terminal Route Map Menu Controller
def main():
    roster = load_student()

    while True:
        print("\n" + "="*45)
        print("    STUDENT PERFORMANCE ANALYTICS SYSTEM")
        print("="*45)
        print("1. Insert Student Record")
        print("2. Display Roster Matrix")
        print("3. Identify Target ID Entry")
        print("4. Analyze Overall Matrix Parameters")
        print("5. Shift Grades (Broadcasting +5 Grace)")
        print("6. Parse Top Performers (>85 Average)")
        print("7. Process Dot Product Weighted Analytics")
        print("8. Populate Database via Random Generation")
        print("9. Shutdown Application Context")

        input_vector = input("\nSelect processing route (1-9): ")

        if input_vector == '1': add_Student(roster)
        elif input_vector == '2': view_students(roster)
        elif input_vector == '3': search_student(roster)
        elif input_vector == '4': analyze_marks(roster)
        elif input_vector == '5': apply_grace(roster)
        elif input_vector == '6': filter_toppers(roster)
        elif input_vector == '7': weighted_scores(roster)
        elif input_vector == '8': generate_random_data(roster)
        elif input_vector == '9':
            print("Closing local IO pipes. Safe shutdown confirmed.")
            break
        else:
            print("Routing error. Target value options constrained from 1 to 9.")

if __name__ == "__main__":
    main()
