import csv
import os

DATA_FILE = "students_data.csv"

def initialize_csv():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Roll No", "Name", "Math", "Physics", "CS", "Average", "Grade"])

def calculate_grade(avg):
    if avg >= 90: return 'A+'
    elif avg >= 80: return 'A'
    elif avg >= 70: return 'B'
    elif avg >= 60: return 'C'
    elif avg >= 50: return 'D'
    else: return 'F'

def add_student():
    print("\n--- ADD STUDENT RECORD ---")
    roll_no = input("Enter Roll Number: ").strip()
    name = input("Enter Student Name: ").strip()
    
    marks = []
    subjects = ["Math", "Physics", "CS"]
    for sub in subjects:
        while True:
            try:
                val = float(input(f"Enter marks for {sub} (0-100): "))
                if 0 <= val <= 100:
                    marks.append(val)
                    break
                else:
                    print("❌ [INVALID INPUT] Marks must be between 0 and 100!")
            except ValueError:
                print("❌ [TYPE ERROR] Textual input detected! Please enter valid numeric values like '85'.")
    
    avg = round(sum(marks) / len(marks), 2)
    grade = calculate_grade(avg)
    
    with open(DATA_FILE, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([roll_no, name, marks[0], marks[1], marks[2], avg, grade])
    
    print(f"\n[SUCCESS] Record added for {name} (Roll: {roll_no}). Average: {avg}%, Grade: {grade}")
    
    if avg < 50.0:
        print(f"⚠️ [AT-RISK WARNING] Student average is below 50.0% ({avg}%)! Remedial counseling required.")

def view_records():
    print("\n--- ALL STUDENT RECORDS ---")
    if not os.path.exists(DATA_FILE):
        print("No records found.")
        return
    
    with open(DATA_FILE, mode='r') as file:
        reader = csv.reader(file)
        for row in reader:
            print(f"{row[0]:<10} | {row[1]:<15} | M:{row[2]:<5} | P:{row[3]:<5} | CS:{row[4]:<5} | Avg:{row[5]:<6} | Grade:{row[6]}")

def analyze_performance():
    print("\n--- CLASS PERFORMANCE ANALYTICS & RISK MONITOR ---")
    if not os.path.exists(DATA_FILE):
        print("No data available for analysis.")
        return
    
    records = []
    with open(DATA_FILE, mode='r') as file:
        reader = csv.reader(file)
        header = next(reader)
        for row in reader:
            records.append({
                "roll": row[0],
                "name": row[1],
                "m": float(row[2]),
                "p": float(row[3]),
                "cs": float(row[4]),
                "avg": float(row[5]),
                "grade": row[6]
            })
    
    if not records:
        print("No student data found.")
        return

    class_avg = sum(r["avg"] for r in records) / len(records)
    m_avg = sum(r["m"] for r in records) / len(records)
    p_avg = sum(r["p"] for r in records) / len(records)
    cs_avg = sum(r["cs"] for r in records) / len(records)
    
    print(f"Total Students Tracked : {len(records)}")
    print(f"Overall Class Average   : {class_avg:.2f}%")
    print(f"Subject Averages       : Math: {m_avg:.2f} | Physics: {p_avg:.2f} | CS: {cs_avg:.2f}")
    
    # Weak subject identification
    sub_means = {"Math": m_avg, "Physics": p_avg, "CS": cs_avg}
    weakest_sub = min(sub_means, key=sub_means.get)
    print(f"🚨 [WEAK SUBJECT ALERT] Lowest scoring subject is '{weakest_sub}' with mean score of {sub_means[weakest_sub]:.2f}%")

    # At-risk list
    at_risk = [r for r in records if r["avg"] < 50.0]
    print(f"\n--- AT-RISK STUDENTS LIST (<50% threshold) ---")
    if at_risk:
        for r in at_risk:
            print(f"⚠️ [WARNING] Roll: {r['roll']} | Name: {r['name']} | Avg: {r['avg']}% | Grade: {r['grade']}")
    else:
        print("✔ Safe [✓] All students are performing above the 50.0% passing threshold.")

def main():
    initialize_csv()
    while True:
        print("\n" + "="*45)
        print("  STUDENT PERFORMANCE ANALYSIS DASHBOARD")
        print("="*45)
        print("1. Add Student Record")
        print("2. View All Student Records")
        print("3. View Performance Analytics & Risk Alerts")
        print("4. Exit Application")
        
        choice = input("Select Option (1-4): ").strip()
        if choice == '1':
            add_student()
        elif choice == '2':
            view_records()
        elif choice == '3':
            analyze_performance()
        elif choice == '4':
            print("Exiting application safely... Goodbye!")
            break
        else:
            print("Invalid choice! Enter between 1-4.")

if __name__ == "__main__":
    main()