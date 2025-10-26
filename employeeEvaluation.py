def evaluate_employee(punctuality, task_completion, teamwork, innovation):
    score = 0

    # Assign scores based on inputs
    if punctuality == "high":
        score += 2
    elif punctuality == "medium":
        score += 1

    if task_completion == "high":
        score += 3
    elif task_completion == "medium":
        score += 2

    if teamwork == "high":
        score += 2
    elif teamwork == "medium":
        score += 1

    if innovation == "high":
        score += 3
    elif innovation == "medium":
        score += 2

    # Decision rules
    if score >= 9:
        return "Excellent Performance"
    elif score >= 6:
        return "Good Performance"
    elif score >= 4:
        return "Average Performance"
    else:
        return "Needs Improvement"

# Example usage
if __name__ == "__main__":
    print("Employee Performance Evaluation System")
    punctuality = input("Enter punctuality (high/medium/low): ").lower()
    task_completion = input("Enter task completion (high/medium/low): ").lower()
    teamwork = input("Enter teamwork (high/medium/low): ").lower()
    innovation = input("Enter innovation (high/medium/low): ").lower()

    result = evaluate_employee(punctuality, task_completion, teamwork, innovation)
    print("Evaluation Result:", result)