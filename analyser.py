# PRACTICE 7 — Advanced OOP: Inheritance, Overriding, Polymorphism

# Task 1 — Base Class
class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented — use a child class")

    def print_results(self):
        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"


# Task 2 — Child Class (Variant A)
class GpaAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        gpas = []
        for row in self.students:
            try:
                gpas.append(float(row['GPA']))
            except (ValueError, KeyError):
                print(f"Warning: bad GPA for student {row.get('student_id', '?')} — skipping row.")
                continue

        if not gpas:
            self.result = {}
            return

        # lambda + filter: students with GPA > 3.5
        high_performers = list(filter(lambda g: g > 3.5, gpas))

        self.result = {
            "total_students": len(gpas),
            "average_gpa": round(sum(gpas) / len(gpas), 2),
            "max_gpa": max(gpas),
            "min_gpa": min(gpas),
            "high_performers": len(high_performers)
        }

    # Task 3 — override print_results()
    def print_results(self):
        print("=" * 30)
        print("GPA ANALYSIS REPORT")
        print("=" * 30)
        super().print_results()
        print("=" * 30)

    def __str__(self):
        return f"GpaAnalyser: GPA Statistics, {len(self.students)} students"


# Extra child class — used only to demonstrate polymorphism in Task 5
class CountryAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        countries = {}
        for row in self.students:
            country = row.get('country')
            if not country:
                continue
            countries[country] = countries.get(country, 0) + 1

        # lambda used as sort key
        top_3 = sorted(countries.items(), key=lambda x: x[1], reverse=True)[:3]

        self.result = {
            "total_students": sum(countries.values()),
            "total_countries": len(countries),
            "top_3": top_3
        }

    def print_results(self):
        print("=" * 30)
        print("COUNTRY ANALYSIS REPORT")
        print("=" * 30)
        super().print_results()
        print("=" * 30)

    def __str__(self):
        return f"CountryAnalyser: Country Analysis, {len(self.students)} students"