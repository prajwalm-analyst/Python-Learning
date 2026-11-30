# Start with total_seconds = 5025. Calculate the exact number of hours, remaining minutes, and remaining seconds.

total_seconds = 5025

hours = total_seconds // 3600
remaining_seconds = total_seconds % 3600
minutes = remaining_seconds // 60
seconds = remaining_seconds % 60

converted_time = (f"{hours:02}:{minutes:02d}:{seconds:02d}")
print(converted_time)