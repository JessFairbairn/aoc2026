from  fetch_input import get_input_for_day

from tqdm import tqdm

class ColourTracker:
    COLOURS = "roygbv"
    def __init__(self):
        self.current_num = 0
        self.cumulative_distance = 0

    def move_to_next_letter(self, next_letter):
        while True:
            self.current_num += 1
            if self.current_num == 6:
                assert next_letter in self.COLOURS, f"{next_letter} is not a valid colour"
                self.current_num = 0
            elif self.current_num > 6:
                raise Exception

            self.cumulative_distance += 1

            if self.COLOURS[self.current_num] == next_letter:
                # print(f"Reached {self.COLOURS[self.current_num]}, distance so far = {self.cumulative_distance}")
                return

COLOUR_LIST = get_input_for_day(2)[0]

tracker = ColourTracker()
for letter in (tqdm("z")):
    tracker.move_to_next_letter(letter)
print(tracker.cumulative_distance)