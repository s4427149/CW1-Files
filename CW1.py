# Used to convert permitted maintenance times to minutes
from datetime import datetime

# Import custom functions for report processing and plotting
import custom_module

# Store the permitted maintenance time range extracted from each report
permittedTimes = []

# Store station coordinates for plotting
longitudes = []
latitudes = []

# Store station names for graph labels
stationNames = []

# Store locations that have COVID issues
covidLocations = []

# Retrieve the permitted maintenance times before writing the report
for fileName in ("report_1.txt", "report_2.txt"):
    with open(fileName, "r", encoding="utf-8") as file:
        permittedTimes.extend(
            time
            for line in file
            if (time := custom_module.permittedTime(line)) is not None
        )

# Split each time range into start and end times
time1, time2 = permittedTimes
start1, end1 = time1.split("-")
start2, end2 = time2.split("-")

# Convert times to minutes for easier calculations
start1 = datetime.strptime(start1, "%H:%M").hour * 60 + datetime.strptime(start1, "%H:%M").minute
end1 = datetime.strptime(end1, "%H:%M").hour * 60 + datetime.strptime(end1, "%H:%M").minute
start2 = datetime.strptime(start2, "%H:%M").hour * 60 + datetime.strptime(start2, "%H:%M").minute
end2 = datetime.strptime(end2, "%H:%M").hour * 60 + datetime.strptime(end2, "%H:%M").minute

# Calculate the duration of each maintenance period
timeDifference1 = end1 - start1
timeDifference2 = end2 - start2

# Calculate and format the average permitted maintenance duration
averageInMinutes = (timeDifference1 + timeDifference2)//2
averageTimeHours = averageInMinutes//60
averageTimeRemaining = averageInMinutes % 60
averageTime = str(averageTimeHours) + ' hours and ' + str(averageTimeRemaining) + ' minutes\n'

# Process both reports and collect the data required for the plot and average calculation
with open("report_output.txt", "w", encoding="utf-8") as reportOutput:
    reportOutput.write('3.2.b.1:\nThe average permitted time is: ' + averageTime + '\n')

    # Loop through each report file
    for fileName in ("report_1.txt", "report_2.txt"):

        # Open the current report and extract the required information
        with open(fileName, "r", encoding="utf-8") as file:
            times, longitude, latitude, hasCOVIDIssues, location = custom_module.search(
                file, reportOutput, fileName)

            # Store all permitted maintenance times for later calculations
            permittedTimes.extend(times)

            # Matplotlib requires complete coordinates, so a station is included only when both longitude and latitude exist
            if longitude is not None and latitude is not None:

                # Append coordinates and location names for plotting
                longitudes.append(longitude)
                latitudes.append(latitude)
                stationNames.append(location)

                # Record locations that contain COVID issues
                if hasCOVIDIssues:
                    covidLocations.append((longitude, latitude))

    # Write the answers to questions 3 and 4 after question 2
    custom_module.writeRequestedSections(
        ("report_1.txt", "report_2.txt"), reportOutput)

# Plot all maintenance station locations on a single graph
custom_module.plot(longitudes, latitudes, stationNames, covidLocations)