from  fetch_input import get_input_for_day

from tqdm import tqdm

class ColourTracker:
    COLOURS = "roygbv"
    def __init__(self):
        self.current_num = 0
        self.cumulative_distance = 0

    def find_max_distance_from_list(self, colour_list: str) -> None:

            new_colour_list = list(colour_list)
            # for colour in colour_list:
            #     distance_travelled, final_position = self.measure_distance_to_letter(colour)
            for _ in range(len(new_colour_list)):
                results_for_each_letter = [self._measure_distance_to_letter(x) for x in new_colour_list]
                max_results = max(results_for_each_letter, 
                        key=lambda tup:
                            tup[0]
                        )
                print(max_results)
                idx = results_for_each_letter.index(max_results)

                self.cumulative_distance += max_results[0]
                self.current_num = max_results[1]
                del new_colour_list[idx]
                
            return self.cumulative_distance

            # while True:
            #     self.current_num += 1
            #     if self.current_num == 6:
            #         assert next_letter in self.COLOURS, f"{next_letter} is not a valid colour"
            #         self.current_num = 0
            #     elif self.current_num > 6:
            #         raise Exception

            #     self.cumulative_distance += 1

            #     if self.COLOURS[self.current_num] == next_letter:
            #         # print(f"Reached {self.COLOURS[self.current_num]}, distance so far = {self.cumulative_distance}")
                    
            #         return

    def _measure_distance_to_letter(self, next_letter: str):
        '''
        :return: Distance travelled, final position
        '''
        temp_current_num = self.current_num
        temp_distance = 0

        while True:
            temp_current_num += 1
            if temp_current_num == 6:
                assert next_letter in self.COLOURS, f"{next_letter} is not a valid colour"
                temp_current_num = 0
            elif temp_current_num > 6:
                raise Exception

            temp_distance += 1

            if self.COLOURS[temp_current_num] == next_letter:
                # print(f"Reached {self.COLOURS[self.current_num]}, distance so far = {self.cumulative_distance}")
                
                return temp_distance, temp_current_num

COLOUR_LIST = get_input_for_day(2)[0]

tracker = ColourTracker()
tracker.find_max_distance_from_list(COLOUR_LIST)
print(tracker.cumulative_distance)