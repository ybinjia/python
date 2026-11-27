def bug_tracking():
    project_name = input("Enter project name: ")
    bug_id = input("Enter bug ID: ")
    bug_desc = input("Enter bug description: ")
    severity = int(input("Enter bug severity score (1-5): "))
    fix_hours = float(input("Enter estimated hours to fix the bug: "))
    hourly_rate = float(input("Enter developer's hourly rate: "))
    reproducible = input("Is the bug reproducible? (yes or no): ").lower()

    fix_cost = fix_hours * hourly_rate
    test_hours = fix_hours * 0.25
    total_hours = fix_hours + test_hours
    total_cost = total_hours * hourly_rate

    is_critical = severity >= 4
    over_eight_hours = fix_hours > 8
    over_onek = total_cost > 1000
    urgent = is_critical and (reproducible == "yes")

    print("\n===== BUG REPORT =====")
    print(f"Project Name: {project_name}")
    print(f"Bug ID: {bug_id}")
    print(f"Description: {bug_desc}")
    print(f"Severity Score: {severity}")
    print(f"Reproducible: {reproducible}")
    print(f"Estimated fix cost: ${fix_cost:.2f}")
    print(f"Estimated fix hours: {fix_hours:.2f}")
    print(f"Testing hours (25%): {test_hours:.2f}")
    print(f"Total estimated hours: {total_hours:.2f}")
    print(f"Total estimated cost: ${total_cost:.2f}")
    print(f"Is critical bug? {is_critical}")
    print(f"Fix takes more than 8 hours? {over_eight_hours}")
    print(f"Total cost over $1000? {over_onek}")
    print(f"Requires urgent attention? {urgent}")


# Call the function
bug_tracking()