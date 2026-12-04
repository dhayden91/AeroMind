import maintenance_utils
import json
from maintenance_task_class import MaintenanceTask

def format_task(task):
    clean_aircraft = task.aircraft.strip().upper()
    clean_discrepancy = task.discrepancy.strip().lower()
    clean_priority = task.priority.strip().upper()
    clean_status = task.status.strip().upper()
    decision = maintenance_utils.check_priority(clean_priority)
    return 'Aircraft: {aircraft} \nDiscrepancy: {discrepancy} \nPriority: {priority} \nStatus: {status} \nDecision: {decision} \n'.format(
        aircraft=clean_aircraft, discrepancy=clean_discrepancy, priority=clean_priority, status=clean_status, decision=decision
        )

def all_tasks(tasks):
    print('ALL MAINTENANCE TASKS\n')
    for task in tasks:
        print(format_task(task))

def high_tasks(tasks):
    print('HIGH PRIORITY TASKS\n')
    for task in tasks:
        if task.priority == 'HIGH':
            print(format_task(task))

def task_counter(tasks):
    open = open_total(tasks)
    closed = closed_total(tasks)
    return {"OPEN": open, "CLOSED": closed}

def open_total(tasks):
    open_count = 0
    for task in tasks:
        if task.status == 'OPEN':
            open_count +=1
    return open_count

def closed_total(tasks):
    closed_count = 0
    for task in tasks:
        if task.status == 'CLOSED':
            closed_count += 1
    return closed_count

def totals_display(open, closed):
    return 'OPEN: ' + str(open) + '\nCLOSED: ' + str(closed)

def report(tasks):
    all_tasks(tasks)
    high_tasks(tasks)
    counter = task_counter(tasks)
    display = totals_display(counter["OPEN"], counter["CLOSED"])
    print("TASK STATUS TOTALS")
    print(display)

def main():
    try:
        with open('maintenance_tasks.json', 'r') as maintenance_json:
            maintenance_data = json.load(maintenance_json)

        maintenance_tasks =[]

        for task in maintenance_data:
            try:
                maintenance_tasks.append(
                    MaintenanceTask(
                        aircraft=task["aircraft"],
                        discrepancy=task["discrepancy"],
                        priority=task["priority"],
                        status=task["status"]
                    )
                )

            except KeyError as error:
                aircraft = task.get("aircraft") or "UNKNOWN"
                print(f"Maintenance task for {aircraft} is missing required field: {error}")
            except ValueError as error:
                aircraft = task.get("aircraft") or "UNKNOWN"
                print(f"Invalid entry for {aircraft}: {error}")

    except FileNotFoundError:
        print("Maintenance data file not found.")
        maintenance_tasks = []
    except json.JSONDecodeError:
        print("Maintenance data file contains invalid JSON")
        maintenance_tasks = []
    assert maintenance_utils.check_priority('HIGH') == "Immediate action required"
    assert maintenance_utils.check_priority('meDium   ') == 'Schedule maintenance soon'
    assert maintenance_utils.check_priority('  LoW  ') == 'Routine maintenance'

    report(maintenance_tasks)

if __name__ == "__main__":
    main()