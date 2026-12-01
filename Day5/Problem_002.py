
def clean_service_jobs(job_list):
    result = []
    for job in job_list:
        job = job.strip()
        if job != "":
            result.append(job)
    return result


def standardize_service_jobs(job_list):
    result = []
    for job in job_list:
        if job.strip() != "":
            result.append(job.upper())
    return result


def count_safety_critical_jobs(job_list):
    keywords = ["BRAKE", "AIRBAG", "STEERING", "TYRE"]
    count = 0

    for job in job_list:
        for word in keywords:
            if word in job.upper():
                count += 1
                break

    return count


def filter_brake_service_jobs(job_list):
    result = []
    for job in job_list:
        if "BRAKE" in job.upper():
            result.append(job)
    return result


def find_longest_service_job(job_list):
    longest = ""

    for job in job_list:
        if job.strip() != "" and len(job) > len(longest):
            longest = job

    return longest


def remove_duplicate_service_jobs(job_list):
    result = []
    seen = []

    for job in job_list:
        if job.strip() != "" and job.lower() not in seen:
            result.append(job)
            seen.append(job.lower())

    return result


def sort_service_jobs(job_list):
    result = []
    for job in job_list:
        if job.strip() != "":
            result.append(job)

    return sorted(result, key=str.lower)


def create_service_job_codes(job_list):
    result = []

    for job in job_list:
        if job.strip() != "":
            words = job.split()
            code = []

            for word in words:
                code.append(word[:3].upper())

            result.append("-".join(code))

    return result


# Main program
import ast

choice = int(input())

if choice != 0:
    job_list = ast.literal_eval(input())

    while choice != 0:

        if choice == 1:
            job_list = clean_service_jobs(job_list)
            print(job_list)

        elif choice == 2:
            job_list = standardize_service_jobs(job_list)
            print(job_list)

        elif choice == 3:
            print(count_safety_critical_jobs(job_list))

        elif choice == 4:
            print(filter_brake_service_jobs(job_list))

        elif choice == 5:
            print(find_longest_service_job(job_list))

        elif choice == 6:
            job_list = remove_duplicate_service_jobs(job_list)
            print(job_list)

        elif choice == 7:
            print(sort_service_jobs(job_list))

        elif choice == 8:
            print(create_service_job_codes(job_list))

        choice = int(input())

