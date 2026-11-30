from datetime import datetime
import custom_module

permittedTimes = []
longitudes = []
latitudes = []
covidLocations = []
#Opens up the report output file and allows it to be read and written to
#Creates a variable called reportOutput
#Loops through both report text files and reads through them calling the active one a variable called 'file'
#Calls in the custom module python file and passes in variables through parameters
with open("report_output.txt", "w", encoding="utf-8") as reportOutput:
    for filename in ("report_1.txt", "report_2.txt"):
        with open(filename, "r", encoding="utf-8") as file:
            times, longitude, latitude, hasCOVIDIssues = custom_module.search(
                file, reportOutput, filename)
            permittedTimes.extend(times)

            if longitude is not None and latitude is not None:
                longitudes.append(longitude)
                latitudes.append(latitude)
                if hasCOVIDIssues:
                    covidLocations.append((longitude, latitude))

# plot once after reading both reports, rather than reopening the graph per line.
custom_module.plot(longitudes, latitudes, covidLocations)

time1, time2 = permittedTimes

start1, end1 = time1.split("-")
start2, end2 = time2.split("-")

start1 = datetime.strptime(start1, "%H:%M").hour * 60 + datetime.strptime(start1, "%H:%M").minute
end1 = datetime.strptime(end1, "%H:%M").hour * 60 + datetime.strptime(end1, "%H:%M").minute
start2 = datetime.strptime(start2, "%H:%M").hour * 60 + datetime.strptime(start2, "%H:%M").minute
end2 = datetime.strptime(end2, "%H:%M").hour * 60 + datetime.strptime(end2, "%H:%M").minute

timeDifference1 = end1 - start1
timeDifference2 = end2 - start2

totalTime = timeDifference1 + timeDifference2
averageInMinutes = totalTime//2

averageTimeHours = averageInMinutes//60
averageTimeRemaining = averageInMinutes % 60

averageTime = str(averageTimeHours) +':'+ str(averageTimeRemaining)

with open("report_output.txt", "a", encoding="utf-8") as reportOutput:
    reportOutput.write('\nThe average permitted time is: ' + averageTime)

print(averageTime)

# 1.	What is the average permitted time length of maintenance? (Times:) COMPLETED
# 2.	Were there COVID issues, and what was the Location? COMPLETED
# 3.	What was the Possession Information of the report with the Ref: P2021/3322141? COMPLETED
# 4.	What were the Planned Works of the report with the Ref: P2021/3532144? COMPLETED
# c)	draw the stations on a graph using their longitude and latitude. 
# Mark the station with Covid issue with red colour text. Put the drawing 
# function in module.py to later call in the main .py file.
# add comments



