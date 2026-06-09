import numpy as np
from collections import Counter

class StatisticsModule:
    @staticmethod
    def parse_file_data(file_bytes):
        lines = file_bytes.decode('utf-8').strip().split('\n')
        numbers = []
        for line in lines:
            for val in line.replace(',', ' ').split():
                try:
                    numbers.append(float(val))
                except ValueError:
                    pass
        return numbers

    @staticmethod
    def calculate_stats(data):
        if not data:
            return {}
        
        arr = np.array(data)
        mean_val = float(np.mean(arr))
        median_val = float(np.median(arr))
        
        counter = Counter(data)
        max_count = max(counter.values())
        modes = [k for k, v in counter.items() if v == max_count]
        mode_val = modes[0] if len(modes) == 1 else modes

        return {
            "mean": mean_val,
            "median": median_val,
            "mode": mode_val
        }