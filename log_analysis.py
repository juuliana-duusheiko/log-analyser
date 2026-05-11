import re
import csv

def get_logs(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return file.readlines()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return []
    
def parse_logs(log_data):
    error_counts = {}
    log_pattern = r"^(?P<date>[\w\s\d:]+).*?:\s+(?P<level>ERROR|INFO|WARNING):\s+(?P<message>.*)"

    for line in log_data:
        match = re.search(log_pattern, line)
        if match:
            date_time = match.group('date')
            log_type = match.group('level')
            message = match.group('message').strip()

            if log_type == 'ERROR':
                error_counts[message] = error_counts.get(message, 0) + 1

    return error_counts

def generate_report(data):
    report_file = 'error_message.csv'
    with open(report_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Error', 'Count'])
        sorted_errors = sorted(data.items(), key=lambda x: x[1], reverse=True)
        writer.writerows(sorted_errors)
    print(f"Report generated: {report_file}")

def main():
    filename = "syslog.log"

    logs = get_logs(filename)
    if logs:
        errors = parse_logs(logs)
        generate_report(errors)

if __name__ == "__main__":
    main()
