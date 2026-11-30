# Functions used to process report data and plot station locations
import matplotlib.pyplot as plt

# Plot station locations and highlight stations with COVID issues
def plot(longitudes, latitudes, stationNames, covidLocations):

    plt.figure(figsize=(9, 6), dpi=90)

    # Loop through every station and its coordinates
    for longitude, latitude, stationName in zip(longitudes, latitudes, stationNames):
        
        # Check whether the station has COVID issues
        hasCovidIssue = (longitude, latitude) in covidLocations

        # Use red for stations requiring COVID consideration
        colour = "red" if hasCovidIssue else "royalblue"

        # Plot the station on the graph as a scatter diagram
        plt.scatter(longitude, latitude, color=colour)

        # Add station name and COVID status to the label
        label = stationName + "\nCOVID Issue" if hasCovidIssue else "\n\n" + stationName
        
        # Display station labels next to the plotted points
        plt.annotate(
            label, (longitude, latitude),
            xytext=(-10, -10) if hasCovidIssue else (-20, 30),
            textcoords="offset points",
            ha="right" if hasCovidIssue else "left",
            va="top" if hasCovidIssue else "center",
            color=colour
        )
        
    plt.margins(y=0.15)

    # Add graph labels and title
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.title("Maintenance Stations 3.2.c")
    plt.show()

# Extract the permitted maintenance time from a report line
def permittedTime(line):

    # Return the time value if the line contains time information
    if "Times" in line:
        return line.split("Times:", 1)[1].strip()
    return None

# Check whether a report contains COVID issues and write results to the output file
def COVIDIssues(line, reportOutput, fileName, currentLocation):
    
    # Record the COVID section and return True when the location has reported issues
    if line.strip() == "COVID Issues":
        reportOutput.write("COVID issues in " + fileName + '\n' + currentLocation + '\n\n')
        return True

    # Write a COVID-free result and return False when no issues are reported
    elif line.strip() == "No COVID Issues":
        reportOutput.write('No COVID issues in ' + fileName + '\n\n')
        return False
    return None

# Write a specified section of a report to the output file
def writeReportSection(lines, heading, reportOutput):

    # Find the requested report section
    for start, line in enumerate(lines):
        if heading in line:
            end = start + 1

            # Continue until a blank line is reached
            while end < len(lines) and lines[end].strip():
                end += 1

            # Write the section to the output report
            reportOutput.writelines(lines[start:end])
            reportOutput.write("\n")
            return

# Write the requested sections in question order
def writeRequestedSections(reportFiles, reportOutput):

    # Keep each reference with its question label and section heading in output order
    sectionsByReference = (
        ("P2021/3322141", "3.2.b.3:", "Possession Information"),
        ("P2021/3532144", "3.2.b.4:", "Planned Works"),
    )

    # Search the reports for each reference, writing its section when found
    for reference, questionNumber, heading in sectionsByReference:
        for fileName in reportFiles:
            with open(fileName, "r", encoding="utf-8") as file:
                lines = file.readlines()

            # Stop searching once this reference has been found
            if any(reference in line for line in lines):
                reportOutput.write(questionNumber + "\n")
                writeReportSection(lines, heading, reportOutput)
                break

# Search a report and return the required information
def search(file, reportOutput, fileName):

    # Store extracted report information using lists, strings, booleans and numeric values
    times = []
    currentLocation = ""
    lines = file.readlines()
    longitude = None
    latitude = None
    hasCOVIDIssues = False

    # Write the question number answered
    reportOutput.write("3.2.b.2:\n")

    # Search the report for information regarding location, times, COVID Issues, longitude and latitude
    for line in lines:

        # Extract the location name
        if "Location:" in line:
            currentLocation = line.split(":", 1)[1].strip()

        # Extract permitted maintenance times
        time = permittedTime(line)
        if time is not None:
            times.append(time)

        # Determine COVID status for the location
        covidStatus = COVIDIssues(line, reportOutput, fileName, currentLocation)
        if covidStatus is not None:
            hasCOVIDIssues = covidStatus

        # Extract longitude coordinate
        if "Longitude:" in line:
            longitude = float(line.split(":", 1)[1].strip())

        # Extract latitude coordinate
        if "Latitude:" in line:
            latitude = float(line.split(":", 1)[1].strip())

    # Return all extracted report information
    return times, longitude, latitude, hasCOVIDIssues, currentLocation