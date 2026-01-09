# 5x5 cinema seating
# A = Available, B = Booked
cinema_seats = [
   ['A', 'A', 'B', 'A', 'A'],
   ['A', 'B', 'B', 'A', 'A'],
   ['A', 'A', 'A', 'A', 'B'],
   ['B', 'A', 'A', 'A', 'A'],
   ['A', 'B', 'A', 'A', 'A']
]

# Total number of seats
def seats_total(seats):
    total = 0
    for row in seats:
        total += len(row)
    return total

# Number of available seats
def seats_available(seats):
    count = 0
    for row in seats:
        for seat in row:
            if seat == 'A':
                count += 1
    return count

# Number of booked seats
def seats_booked(seats):
    count = 0
    for row in seats:
        for seat in row:
            if seat == 'B':
                count += 1
    return count

# Status of a specific seat
def seat_status(seats, row, place):
    # Adjust indices (user gives 1-based, lists are 0-based)
    seat = seats[row-1][place-1]
    if seat == 'A':
        return 'Available'
    else:
        return 'Booked'

# Print cinema information
print('CINEMA INFORMATION TABLE')
print('Total seats:', seats_total(cinema_seats))
print('Seats available:', seats_available(cinema_seats))
print('Seats booked:', seats_booked(cinema_seats))
print('Seat in row 1, place 1:', seat_status(cinema_seats, 1, 1))
print('Seat in row 5, place 5:', seat_status(cinema_seats, 5, 5))
print('Seat in row 3, place 5:', seat_status(cinema_seats, 3, 5))