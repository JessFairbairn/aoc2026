from collections import Counter
import math
with open("inputs/1") as input_file:
    input_strings = input_file.readlines()
LIST = [int(x) for x in input_strings]

counter = Counter(LIST)
most_common_nums = [tup[0] for tup in counter.most_common(3)]
least_common_nums = [tup[0] for tup in counter.most_common()[-3:]]

print(math.prod(most_common_nums))
print(math.prod(least_common_nums))
pass