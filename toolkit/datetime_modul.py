from datetime import datetime
import time


# 1.Display current date and time
def current_datetime():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")



# 2.Calculate difference between two dates/timesstep
def date_difference(date1,date2):
    try:
        d1 = datetime.strptime(date1, "%Y-%m-%d")
        d2 = datetime.strptime(date2, "%Y-%m-%d")
        days =  abs((d2 - d1).days)
        return f"{days} {'day' if days == 1 else 'days'}"
    except ValueError:
        return "Invalid date! Please use YYYY-MM-DD"



# 3. Format date into custom format
def format_date(date):
    try:
        d = datetime.strptime(date, "%Y-%m-%d")
        return d.strftime("%d/%m/%Y")
    except ValueError:
        return "Invalid date! Please use YYYY-MM-DD"




# 4.stopwatch
def stopwatch():
    input("Press Enter to START the stopwatch...")
    start = datetime.now()

    input("Press Enter to STOP...")
    stop = datetime.now()

    total_time = (stop - start).total_seconds()

    print("Stopwatch Time:",round(total_time,2),"seconds")



# 5.Countdown Timer
def countdown(seconds):
    while seconds > 0:
        print(f"Time Remaining: {seconds} seconds")
        time.sleep(1)
        seconds -= 1

    print("\nTime's up!")
