import random
import csv

random.seed(42)  # for reproducible results

# Cambodian-style names
first_names = [
    "Sokha", "Lina", "Vannak", "Kimheng", "Rithy", "Sreypov", "Dara", "Chenda",
    "Mony", "Sophy", "Tola", "Vannakorn", "Sela", "Pheakdey", "Kosal", "Nary",
    "Borey", "Socheata", "Reaksmey", "Chantha", "Seyha", "Pisey", "Vicheka",
    "Malai", "Samnang", "Ravy", "Sophea", "Kiri", "Thyda", "Bunly", "Sovann",
    "Chanthy", "Nika", "Soksan", "Leakhena", "Visal", "Sreyneang", "Rotha",
    "Moniroth", "Kanha", "Sarith", "Chhorvoin", "Phearun", "Narath", "Sreyroth",
    "Hengly", "Sokunthea", "Chhay", "Vicheth", "Ratanak", "Sreyka", "Sopanha",
    "Kimsan", "Vannara"
]

last_names = [
    "Chhay", "Sok", "Meas", "Pov", "Chea", "Nguon", "Heng", "Mao", "Leak",
    "Taing", "Prak", "Sim", "Ouk", "Nov", "Dim", "Yim", "Sun", "Khun", "Toch",
    "Lim", "Chorn", "Muth", "Chum", "Keo", "Touch", "Po", "Ek", "Rath", "Chheng",
    "Tep", "Seng", "Vann", "Kim", "Ros", "Chin", "Ly", "Phal", "Bun", "Thol",
    "Vuth", "Rin", "Choeun", "Koeun"
]

subjects = ["Mathematics", "English", "Physics", "Khmer Literature", "Chemistry"]

# Generate dataset
dataset = []
used_names = set()

while len(dataset) < 100:
    first = random.choice(first_names)
    last = random.choice(last_names)
    name = f"{first} {last}"
    if name in used_names:
        continue
    used_names.add(name)

    scores = {}
    total = 0
    for subj in subjects:
        score = random.randint(50, 98)
        scores[subj] = score
        total += score

    average = total / 5.0

    if average < 60:
        grade = "Fail"
    elif average < 70:
        grade = "D"
    elif average < 80:
        grade = "C"
    elif average < 90:
        grade = "B"
    else:
        grade = "A"

    row = {
        "name": name,
        "Mathematics": scores["Mathematics"],
        "English": scores["English"],
        "Physics": scores["Physics"],
        "Khmer Literature": scores["Khmer Literature"],
        "Chemistry": scores["Chemistry"],
        "total": total,
        "grade": grade
    }
    dataset.append(row)

# Sort by name
dataset.sort(key=lambda x: x["name"])

# Write CSV
with open("students_100.csv", "w", newline="", encoding="utf-8") as f:
    fieldnames = ["name", "Mathematics", "English", "Physics",
                  "Khmer Literature", "Chemistry", "total", "grade"]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(dataset)

print("Created file: students_100.csv")
print(f"Generated {len(dataset)} students")
print("\nFirst 6 students (preview):")
for row in dataset[:6]:
    print(f"{row['name']:<22}  total: {row['total']:3}  grade: {row['grade']}")
