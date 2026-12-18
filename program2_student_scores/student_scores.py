
import requests
import matplotlib.pyplot as plt


url = "https://databasesample.com/mock/curriculum-mapping-and-alignment-tool/student_performances?_expand=student&_limit=20"

try:
   
    response = requests.get(url, timeout=15)
    response.raise_for_status()
    students_data = response.json()

    
    names = []
    scores = []

    for record in students_data:
        student = record.get("student")

        if student and "score" in record:
            names.append(student.get("full_name", "Unknown"))
            scores.append(float(record["score"]))

    if not scores:
        raise ValueError("No student scores were received from the API.")

    
    average = sum(scores) / len(scores)

    print("\nSTUDENT SCORES")
    print("-------------------------")

    for name, score in zip(names, scores):
        print(name, ":", score)

    print("-------------------------")
    print("Average Score:", round(average, 2))

   
    plt.figure(figsize=(12, 6))
    plt.bar(names, scores)

    plt.xlabel("Student Names")
    plt.ylabel("Test Scores")
    plt.title("Student Test Score Analysis")

    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    
    plt.savefig("student_scores.png")
    plt.show()

    print("\nChart saved as student_scores.png")

except requests.exceptions.RequestException as error:
    print("API connection error:", error)

except (ValueError, KeyError) as error:
    print("Data processing error:", error)
