day=input().strip
# Remove the leading and trailing spaces
attendes=int(input("Enter the number of attendees: "))



#Function in pytthon
def classifySuccessOfPArty():
    weekdays=["MON","TUE","WED","THU"]
    WEEKENDS=["FRI","SAT","SUN"]
    
    if day in weekdays:
        if 700<=attendes<=1000:
            return "Successful"
        else:
            return "Unsuccessful"
    if day in WEEKENDS:
        if attendes>=1500:
            return "Successful"
        else:
            return "Unsuccessful"
            