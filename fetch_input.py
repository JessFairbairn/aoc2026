import requests

def get_input_for_day(day_number: int) -> list[str]:
    try:
        with open(f"inputs/{day_number}") as input_file:
            return input_file.readlines()
    except FileNotFoundError:
        pass

    with open(".session_code") as session_file:
        session_code = session_file.read()
    print(f"Downloading new input for day {day_number}...")
    result = requests.get(
        f"https://adventofcode.com/2026/day/{day_number}/input",
        cookies={"session":session_code})
    result.raise_for_status()

    with open(f"inputs/{day_number}", "w") as input_file:
        input_file.write(result.text)

    return result.text.strip().splitlines()
    pass

if __name__ == "__main__":
    get_input_for_day(1)