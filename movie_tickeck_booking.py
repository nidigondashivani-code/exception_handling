class BookingError(Exception):
    pass


class InvalidTicketCount(BookingError):
    def __init__(self, message="Invalid ticket count"):
        self.message = message
        super().__init__(self.message)


class SeatsNotAvailable(BookingError):
    def __init__(self, message="Requested seats not available"):
        self.message = message
        super().__init__(self.message)


class BookingLimitExceeded(BookingError):
    def __init__(self, message="Maximum booking limit exceeded"):
        self.message = message
        super().__init__(self.message)


available_seats = 50
max_booking_limit = 10

try:
    tickets = int(input("Enter number of tickets to book: "))

    if tickets <= 0:
        raise InvalidTicketCount()

    elif tickets > max_booking_limit:
        raise BookingLimitExceeded()

    elif tickets > available_seats:
        raise SeatsNotAvailable()

    available_seats -= tickets
    print("Booking successful")
    print("Remaining seats:", available_seats)

except (InvalidTicketCount,
        SeatsNotAvailable,
        BookingLimitExceeded) as e:
    print(e)

except ValueError:
    print("Please enter numeric values only")

finally:
    print("Booking session ended")