def format_time(hour, minute, separator=":"):
    if hour < 0 or hour>23 or minute < 0 or minute > 59  :
        return "Ошибка времени"
    elif minute <10 and hour <10:
            return "0"+str(hour)+separator+"0"+str(minute)
    elif hour <10:
        return "0"+str(hour)+separator+str(minute)
    elif minute <10:
        return str(hour)+separator+"0"+str(minute)
    else:
        return str(hour)+separator+str(minute)
def lesson_label(subject, hour, minute):
    return subject+" - "+format_time(hour, minute)
print(format_time(9,7897))
print(format_time(14, 30, separator="."))
print(lesson_label("Информатика", 8, 15))
print(lesson_label("Математика", 25, 10))