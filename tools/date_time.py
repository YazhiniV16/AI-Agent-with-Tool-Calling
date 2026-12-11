
from datetime import datetime


def get_current_date():
    """
    Return the current date.
    """

    current_date = datetime.now()

    return current_date.strftime("%d-%m-%Y")


def get_current_time():
    """
    Return the current time.
    """

    current_time = datetime.now()

    return current_time.strftime("%H:%M:%S")


def get_current_datetime():
    """
    Return the current date and time.
    """

    current_datetime = datetime.now()

    return current_datetime.strftime("%d-%m-%Y %H:%M:%S")
