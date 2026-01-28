def scan_logs(file_path):
    errors = []

    with open(file_path) as f:
        for line in f:
            if "ERROR" in line:
                errors.append(line)

    return errors
