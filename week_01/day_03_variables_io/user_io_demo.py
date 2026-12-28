name = "Satish"
hours_studied = float(input("Enter study hours: "))
exercises_done = int(input("Enter exercises completed: "))

if exercises_done > 0:
    avg_minutes = (hours_studied * 60) / exercises_done
    print("Average minutes per exercise:", round(avg_minutes, 1))
else:
    print("No exercises completed yet.")

print(f"Learner: {name} | Study Hours: {hours_studied} | Exercises: {exercises_done}")
