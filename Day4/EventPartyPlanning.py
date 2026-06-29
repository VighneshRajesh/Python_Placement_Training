#input:day = "MON" , attendees = 800
#weekday party from 700 to 1000 is successful
#weekend party successful at least 1500

day=input("Enter the day of the week (e.g., MON, TUE, WED, THU, FRI, SAT, SUN): ").strip().upper()
#strip for removing any leading/trailing whitespace and converting to uppercase
#upper is to uppecase input
attendees=int(input("Enter the number of attendees: "))

def classifySuccessOfParty(day, attendees):
    if day in ["MON", "TUE", "WED", "THU", "FRI"]:
        if 700 <= attendees <= 1000:
            return "The weekday party is successful."
        else:
            return "The weekday party is not successful."
    elif day in ["SAT", "SUN"]:
        if attendees >= 1500:
            return "The weekend party is successful." 
        else:
            return "The weekend party is not successful."  
    else:
        return "Invalid Input"
    
result = classifySuccessOfParty(day, attendees)
print(result)

