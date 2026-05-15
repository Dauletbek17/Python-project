from analytics import FileManager, DataLoader, ResultSaver, Report
from analytics.analyser import GpaAnalyser, CountryAnalyser


# Lambda / Map / Filter section (kept from Practice 5)
def lambda_filter_section(students):
    print("-" * 30)
    print("Lambda / Map / Filter")
    print("-" * 30)

    # filter: GPA > 3.8
    high_gpa = list(filter(lambda s: float(s['GPA']) > 3.8, students))
    print(f"{'Students with GPA > 3.8':<25}: {len(high_gpa)}")

    # map: extract all GPA values
    gpa_values = list(map(lambda s: float(s['GPA']), students))
    print(f"{'GPA values (first 5)':<25}: {gpa_values[:5]}")

    # filter: study_hours_per_day > 4
    hard_workers = list(filter(lambda s: float(s['study_hours_per_day']) > 4, students))
    print(f"{'Students studying > 4 hrs':<25}: {len(hard_workers)}")

    print("-" * 30)


def main():
    # File / folder checks (Practice 4, os module + exception handling)
    fm = FileManager('students.csv')
    if not fm.check_file():
        print("Stopping program.")
        return
    fm.create_output_folder()

    # CSV reading (Practice 4)
    dl = DataLoader('students.csv')
    dl.load()
    dl.preview()

    if not dl.students:
        print("No data loaded — stopping program.")
        return

    # Lambda / filter section (Practice 5)
    lambda_filter_section(dl.students)

    # Test exception handling with a wrong filename
    bad = DataLoader('wrong_file.csv')
    bad.load()

    # Practice 7 — Task 5: Polymorphism
    # Same method calls on different analyser types.
    # The loop does NOT know the concrete class of each object.
    analysers = [
        GpaAnalyser(dl.students),
        CountryAnalyser(dl.students)
    ]

    print()
    print("-" * 30)
    print("Running all analysers:")
    print("-" * 30)
    for a in analysers:
        print(a)              # __str__ override
        a.analyse()           # analyse() override
        a.print_results()     # print_results() override
        print()

    # Practice 7 — Task 4: Association (Report uses analyser + saver)
    main_analyser = analysers[0]   # GpaAnalyser
    saver = ResultSaver(main_analyser.result, 'output/result.json')
    report = Report(main_analyser, saver)
    report.generate()


if __name__ == "__main__":
    main()