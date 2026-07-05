class Time:
    def __init__(self, hours, minutes, seconds):   # corrected
        self.hours = hours
        self.minutes = minutes
        self.seconds = seconds

    def __add__(self, other_time):                  # corrected
        # Check if the other_time is a Time object
        if not isinstance(other_time, Time):
            raise TypeError("Can only add Time objects together")

        # Add the hours, minutes, and seconds, and handle carryover
        total_seconds = self.seconds + other_time.seconds
        total_minutes = self.minutes + other_time.minutes
        total_hours = self.hours + other_time.hours

        if total_seconds >= 60:
            total_minutes += total_seconds // 60
            total_seconds %= 60

        if total_minutes >= 60:
            total_hours += total_minutes // 60
            total_minutes %= 60

        return Time(total_hours, total_minutes, total_seconds)

    def __str__(self):                              # corrected
        return f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:02d}"


# Example usage:
time1 = Time(2, 30, 45)
time2 = Time(1, 45, 30)

result = time1 + time2
print("Time 1:", time1)
print("Time 2:", time2)
print("Time 1 + Time 2:", result)
