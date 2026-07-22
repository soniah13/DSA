def max_meeting(meetings):
    meetings.sort(key=lambda x:x[1])
    booked_meetings= []
    last_meeting = -1
    for current_meeting in meetings:
        start_time =  current_meeting[0]
        end_time = current_meeting[1]
        if start_time >= last_meeting:
            booked_meetings.append(current_meeting)
            last_meeting = end_time
    return booked_meetings

bookings = [[9,10], [9,11], [10,11],[10,12],[11,13]]
print(f"scheduled meetings:  {max_meeting(bookings)}")
max_meeting(bookings)