# 4. Take time (hours and minutes) and print the smaller angle between the hour and minute hands.

hour = int(input("Enter hour: "))
minute = int(input("Enter minute: "))

min_angle = 6*minute # Minute hand moves 360° in 60 mins = 6° per minute
hour_angle = 30*(hour%12) + 0.5*minute # Hour hand moves 360° in 12 hrs = 30° per hour + 0.5° per minute

diff = abs(min_angle - hour_angle)
smaller_angle = min(diff, 360 - diff) # A clock circle is 360°, so pick the smaller of the two angles

print(smaller_angle)