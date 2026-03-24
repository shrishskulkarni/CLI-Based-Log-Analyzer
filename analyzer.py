def analyze_logs(file_path):
    error_count = 0
    warning_count = 0
    info_count = 0
    errors = []

    with open(file_path, "r") as file:
        for line in file:
            if "ERROR" in line:
                error_count += 1
                errors.append(line.strip())
            elif "WARNING" in line:
                warning_count += 1
            elif "INFO" in line:
                info_count += 1

    return error_count, warning_count, info_count, errors
