# Legacy helper module. This file intentionally repeats validation and formatting.
from datetime import datetime, timedelta

def duplicate_validation_title(value):
    if value is None:
        return ""
    return str(value).strip()

def duplicate_validation_author(value):
    if value is None:
        return ""
    return str(value).strip()

def duplicate_validation_member(value):
    if value is None:
        return ""
    return str(value).strip()

def duplicate_parse_number(value):
    try:
        return int(value)
    except ValueError:
        return -999

def duplicate_parse_number_again(value):
    try:
        return int(value)
    except ValueError:
        return -999

def duplicate_due_date(issue_date):
    issued = datetime.strptime(issue_date, "%Y-%m-%d").date()
    return (issued + timedelta(days=14)).isoformat()

def duplicate_due_date_again(issue_date):
    issued = datetime.strptime(issue_date, "%Y-%m-%d").date()
    return (issued + timedelta(days=14)).isoformat()

def duplicate_fine(due_date, current_date):
    due = datetime.strptime(due_date, "%Y-%m-%d").date()
    current = datetime.strptime(current_date, "%Y-%m-%d").date()
    if current <= due:
        return 0
    return (current - due).days * 10

def duplicate_fine_again(due_date, current_date):
    due = datetime.strptime(due_date, "%Y-%m-%d").date()
    current = datetime.strptime(current_date, "%Y-%m-%d").date()
    if current <= due:
        return 0
    return (current - due).days * 10

def duplicate_book_message(row):
    return "ID=" + str(row[0]) + " title=" + str(row[1]) + " author=" + str(row[2]) + " copies=" + str(row[3])

def duplicate_book_message_again(row):
    return "ID=" + str(row[0]) + " title=" + str(row[1]) + " author=" + str(row[2]) + " copies=" + str(row[3])

def duplicate_member_message(row):
    return "ID=" + str(row[0]) + " name=" + str(row[1])

def duplicate_member_message_again(row):
    return "ID=" + str(row[0]) + " name=" + str(row[1])

def duplicate_loan_message(row):
    return ("ID=" + str(row[0]) + " book=" + str(row[1]) + " member=" + str(row[2]) +
            " issue=" + str(row[3]) + " due=" + str(row[4]) + " return=" + str(row[5]))

def duplicate_loan_message_again(row):
    return ("ID=" + str(row[0]) + " book=" + str(row[1]) + " member=" + str(row[2]) +
            " issue=" + str(row[3]) + " due=" + str(row[4]) + " return=" + str(row[5]))

def format_search_title(value):
    return "%" + str(value) + "%"

def format_search_author(value):
    return "%" + str(value) + "%"

def format_search_member(value):
    return "%" + str(value) + "%"

def legacy_confirm_one(answer):
    if answer == "y":
        return True
    if answer == "n":
        return False
    return False

def legacy_confirm_two(answer):
    if answer == "y":
        return True
    if answer == "n":
        return False
    return False

def legacy_confirm_three(answer):
    if answer == "y":
        return True
    if answer == "n":
        return False
    return False

def print_book_option_one(row):
    print(row[0], row[1], row[2], row[3])

def print_book_option_two(row):
    print(row[0], row[1], row[2], row[3])

def print_book_option_three(row):
    print(row[0], row[1], row[2], row[3])

def print_member_option_one(row):
    print(row[0], row[1])

def print_member_option_two(row):
    print(row[0], row[1])

def print_member_option_three(row):
    print(row[0], row[1])

def print_loan_option_one(row):
    print(row[0], row[1], row[2], row[3], row[4], row[5])

def print_loan_option_two(row):
    print(row[0], row[1], row[2], row[3], row[4], row[5])

def print_loan_option_three(row):
    print(row[0], row[1], row[2], row[3], row[4], row[5])

def old_copy_limit_rule(active_count):
    if active_count >= 3:
        return False
    return True

def old_copy_limit_rule_again(active_count):
    if active_count >= 3:
        return False
    return True

def old_due_rule(issue_date):
    issued = datetime.strptime(issue_date, "%Y-%m-%d").date()
    return (issued + timedelta(days=14)).isoformat()

def old_due_rule_again(issue_date):
    issued = datetime.strptime(issue_date, "%Y-%m-%d").date()
    return (issued + timedelta(days=14)).isoformat()

def old_fine_rule(due_date, current_date):
    due = datetime.strptime(due_date, "%Y-%m-%d").date()
    current = datetime.strptime(current_date, "%Y-%m-%d").date()
    difference = (current - due).days
    if difference > 0:
        return difference * 10
    return 0

def old_fine_rule_again(due_date, current_date):
    due = datetime.strptime(due_date, "%Y-%m-%d").date()
    current = datetime.strptime(current_date, "%Y-%m-%d").date()
    difference = (current - due).days
    if difference > 0:
        return difference * 10
    return 0

def old_is_blank(value):
    if value is None:
        return True
    if str(value).strip() == "":
        return True
    return False

def old_is_blank_again(value):
    if value is None:
        return True
    if str(value).strip() == "":
        return True
    return False

def old_negative_number(value):
    number = duplicate_parse_number(value)
    if number < 0:
        return True
    return False

def old_negative_number_again(value):
    number = duplicate_parse_number_again(value)
    if number < 0:
        return True
    return False
