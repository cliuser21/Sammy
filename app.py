from datetime import date, timedelta
import random

from flask import Flask, render_template, request

app = Flask(__name__)

DEPARTMENTS = ["Sales", "Engineering", "HR", "Marketing", "Support"]
EMPLOYEE_COUNT = 100000

FIRST_NAMES = [
    "Ava", "Liam", "Noah", "Emma", "Olivia", "Ethan", "Isabella", "Sophia", "Mia", "Benjamin",
    "Harper", "Elijah", "Amelia", "Lucas", "Charlotte", "Henry", "Evelyn", "Mason", "Aria", "Logan",
    "Aiden", "Chloe", "Jackson", "Grace", "Samuel", "Scarlett", "Owen", "Hannah", "Caleb", "Lily",
    "Wyatt", "Addison", "Oliver", "Zoey", "Leo", "Nora", "Jacob", "Stella", "Michael", "Ellie",
    "Julian", "Victoria", "Isaac", "Avery", "Nathan", "Penelope", "Daniel", "Layla", "Luke", "Riley"
]

LAST_NAMES = [
    "Meyer", "Garcia", "Brooks", "Holland", "Chang", "Parker", "Murphy", "Adams", "Hart", "Nguyen",
    "Kelly", "Bennett", "Ramirez", "Collins", "Rivera", "Price", "Reed", "Bishop", "Morales", "Cole",
    "Bell", "Russell", "Howard", "Ward", "Cook", "Gray", "Price", "Diaz", "Bailey", "Cruz",
    "Kim", "Lee", "Chen", "Wilson", "Howard", "Morris", "Long", "Brooks", "Hughes", "Ward",
    "Fisher", "Rogers", "Reed", "Cox", "Bryant", "Wood", "Henderson", "Lane", "Hunter", "Bishop"
]

TITLES_BY_DEPT = {
    "Sales": ["Account Executive", "Business Development", "Sales Manager", "Client Success"] ,
    "Engineering": ["Data Engineer"],
    "HR": ["Recruiter", "HR Generalist", "People Operations", "HR Business Partner"],
    "Marketing": ["Content Strategist", "Brand Manager", "Digital Marketing", "SEO Specialist"],
    "Support": ["Support Specialist", "Customer Success", "Technical Support", "Service Coordinator"]
}

SALARY_RANGES = {
    "Sales": (52000, 90000),
    "Engineering": (75000, 140000),
    "HR": (48000, 85000),
    "Marketing": (52000, 98000),
    "Support": (42000, 76000)
}

ORIGINS = [
    "USA", "India", "Canada", "Germany", "Brazil",
    "Mexico", "France", "Australia", "Kenya",
    "Nigeria", "Philippines", "China"
]

LOCATIONS = ["New York", "San Francisco", "Chicago", "Austin", "Boston", "Seattle", "Denver", "Atlanta"]


def get_data_engineer_salary_bounds(experience_years):
    if experience_years < 1:
        return 71000, 82000
    if experience_years <= 4:
        return 90000, 105000
    if experience_years <= 7:
        return 110000, 135000
    if experience_years <= 10:
        return 130000, 160000
    return 150000, 185000

random.seed(42)


def generate_employees():
    employees = []
    hire_start = date(2016, 1, 1)

    for department in DEPARTMENTS:
        titles = TITLES_BY_DEPT[department]

        for index in range(EMPLOYEE_COUNT // len(DEPARTMENTS)):
            first = FIRST_NAMES[(len(FIRST_NAMES) + index) % len(FIRST_NAMES)]
            last = LAST_NAMES[(index * 3) % len(LAST_NAMES)]
            name = f"{first} {last}"
            title = titles[index % len(titles)]
            experience_years = random.choice([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 16])
            origin = random.choices(ORIGINS, weights=[6, 4, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1])[0]
            native_status = "American" if origin == "USA" else "Non-American"
            age = random.randint(24, 57)
            location = random.choice(LOCATIONS)
            hire_date = hire_start + timedelta(days=random.randint(0, 2800))

            if title == "Data Engineer":
                salary_min, salary_max = get_data_engineer_salary_bounds(experience_years)
            else:
                salary_min, salary_max = SALARY_RANGES[department]

            salary = random.randrange(salary_min, salary_max + 1, 1000)

            employees.append(
                {
                    "id": len(employees) + 1,
                    "name": name,
                    "department": department,
                    "title": title,
                    "salary": salary,
                    "age": age,
                    "location": location,
                    "hire_date": hire_date.strftime("%Y-%m-%d"),
                    "experience_years": experience_years,
                    "native_status": native_status,
                    "origin": origin,
                }
            )

    return employees


EMPLOYEES = generate_employees()


def calculate_department_metrics(employees):
    metrics = []

    for department in DEPARTMENTS:
        group = [e for e in employees if e["department"] == department]
        total_salary = sum(e["salary"] for e in group)
        average_salary = total_salary / len(group) if group else 0
        average_age = sum(e["age"] for e in group) / len(group) if group else 0
        highest = max(group, key=lambda e: e["salary"]) if group else None
        lowest = min(group, key=lambda e: e["salary"]) if group else None

        metrics.append(
            {
                "name": department,
                "count": len(group),
                "average_salary": round(average_salary, 2),
                "average_age": round(average_age, 1),
                "total_payroll": total_salary,
                "highest_salary": highest["salary"] if highest else 0,
                "lowest_salary": lowest["salary"] if lowest else 0,
            }
        )

    return sorted(metrics, key=lambda item: item["highest_salary"], reverse=True)


def calculate_overall_metrics(employees):
    total_employees = len(employees)
    total_payroll = sum(e["salary"] for e in employees)
    average_salary = total_payroll / total_employees if total_employees else 0
    average_age = sum(e["age"] for e in employees) / total_employees if total_employees else 0
    top_earners = sorted(employees, key=lambda e: e["salary"], reverse=True)[:3]
    newest_hires = sorted(employees, key=lambda e: e["hire_date"], reverse=True)[:3]

    return {
        "total_employees": total_employees,
        "total_payroll": total_payroll,
        "average_salary": round(average_salary, 2),
        "average_age": round(average_age, 1),
        "top_earners": top_earners,
        "newest_hires": newest_hires,
    }


EXP_BINS = ["<1", "1-4", "5-7", "8-10", "11+"]


def get_experience_bucket(experience_years):
    if experience_years < 1:
        return "<1"
    if experience_years <= 4:
        return "1-4"
    if experience_years <= 7:
        return "5-7"
    if experience_years <= 10:
        return "8-10"
    return "11+"


def calculate_data_engineer_summary(employees):
    summary = {
        "count": len(employees),
        "average_salary": 0,
        "highest_salary": 0,
        "lowest_salary": 0,
        "experience_breakdown": {
            "<1": 0,
            "1-4": 0,
            "5-7": 0,
            "8-10": 0,
            "11+": 0,
        },
        "nationality_counts": {
            "American": 0,
            "Non-American": 0,
        },
    }

    if not employees:
        return summary

    summary["average_salary"] = round(sum(e["salary"] for e in employees) / len(employees), 2)
    summary["highest_salary"] = max(e["salary"] for e in employees)
    summary["lowest_salary"] = min(e["salary"] for e in employees)

    for employee in employees:
        experience_years = employee["experience_years"]
        bucket = get_experience_bucket(experience_years)
        summary["experience_breakdown"][bucket] += 1
        summary["nationality_counts"][employee["native_status"]] += 1

    return summary


def calculate_department_experience_salary(employees):
    grouped = []

    for department in DEPARTMENTS:
        dept_employees = [e for e in employees if e["department"] == department]
        row = {"department": department}

        for bucket in EXP_BINS:
            bucket_employees = [e for e in dept_employees if get_experience_bucket(e["experience_years"]) == bucket]
            if bucket_employees:
                row[bucket] = round(sum(e["salary"] for e in bucket_employees) / len(bucket_employees), 2)
            else:
                row[bucket] = 0
            row[f"{bucket}_count"] = len(bucket_employees)

        grouped.append(row)

    return grouped


@app.route("/")
def home():
    overall = calculate_overall_metrics(EMPLOYEES)
    department_metrics = calculate_department_metrics(EMPLOYEES)
    busiest = max(department_metrics, key=lambda item: item["count"])
    highest_paid = max(department_metrics, key=lambda item: item["average_salary"])

    return render_template(
        "index.html",
        overall=overall,
        busiest=busiest,
        highest_paid=highest_paid,
        departments=department_metrics,
    )


@app.route("/dashboard")
def dashboard():
    selected_native = request.args.get("native", "All")
    selected_department = request.args.get("department", "All")

    filtered_employees = [
        employee
        for employee in EMPLOYEES
        if (selected_native == "All" or employee["native_status"] == selected_native)
        and (selected_department == "All" or employee["department"] == selected_department)
    ]

    department_metrics = calculate_department_metrics(filtered_employees)
    overall = calculate_overall_metrics(filtered_employees)
    data_engineers = [
        employee for employee in filtered_employees if employee["title"] == "Data Engineer"
    ]
    data_engineer_summary = calculate_data_engineer_summary(data_engineers)
    data_engineers = sorted(
        [employee for employee in filtered_employees if employee["title"] == "Data Engineer"],
        key=lambda e: e["salary"],
        reverse=True,
    )
    data_engineer_summary = calculate_data_engineer_summary(data_engineers)
    dept_experience_salary = calculate_department_experience_salary(filtered_employees)

    return render_template(
        "dashboard.html",
        departments=department_metrics,
        overall=overall,
        employees=filtered_employees,
        native_options=["All", "American", "Non-American"],
        department_options=["All"] + DEPARTMENTS,
        selected_native=selected_native,
        selected_department=selected_department,
        data_engineers=data_engineers,
        data_engineer_summary=data_engineer_summary,
        dept_experience_salary=dept_experience_salary,
        exp_bins=EXP_BINS,
    )


if __name__ == "__main__":
    app.run(debug=True)
