"""
Task 2: Airport Luggage Tracker
At Jos Airport, the luggage department tracked passengers and their luggage weights:

luggage = [("Alice", 23),( "Bob", 18), ("Charlie", 25)]

- you need to map each user to its corresponding luggage weight value.

Before the flight took off:
- A late passenger "Daisy" checked in with 20kg of luggage.
- Bob’s luggage went missing.
- The staff prepared a daily report before resetting for the next flight.
"""
luggage = [("Alice", 23), ( "Bob", 18), ("Charlie", 25)]
luggage2 = dict(luggage)
print (luggage2)
#Add Daisy
luggage2["Daisy"] = 20
print (luggage2)
#Remove Bob
missing = luggage2.pop("Bob")
print (luggage2)
#Daily Report
dailyReport = {
    "Available Luggage": luggage2,
    "Missing Luggage": luggage[1]
}
print(dailyReport)
