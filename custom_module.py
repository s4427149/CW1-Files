import matplotlib.pyplot as plt

def plot(longitudes, latitudes, covidLocations):
    for longitude, latitude in zip(longitudes, latitudes):
        hasCovidIssue = (longitude, latitude) in covidLocations
        colour = "red" if hasCovidIssue else "purple"
        label = "COVID issue" if hasCovidIssue else "Station"
        plt.scatter(longitude, latitude, color=colour)
        plt.text(longitude, latitude, label, color=colour)

    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.title("Maintenance Stations")
    plt.show()

def permittedTime(line):
    if "Times" in line:
        return line.split("Times:", 1)[1].strip()
    return None

def COVIDIssues(line, reportOutput, filename, currentLocation):
    if line.strip() == "COVID Issues":
        reportOutput.write("\nCOVID issues in " + filename + '\n' + currentLocation + '\n')
        hasCOVIDIssues = True
        return hasCOVIDIssues
    elif line.strip() == "No COVID Issues":
        reportOutput.write('No COVID issues in ' + filename + '\n')

def writeReportSection(lines, heading, reportOutput):
    for start, line in enumerate(lines):
        if heading in line:
            end = start + 1
            while end < len(lines) and lines[end].strip():
                end += 1

            reportOutput.writelines(lines[start:end])
            reportOutput.write("\n")
            return

def search(file, reportOutput, filename):
    times = []
    currentLocation = ""
    lines = file.readlines()
    longitude = None
    latitude = None
    hasCOVIDIssues = False

    sectionsByReference = {
        "P2021/3322141": "Possession Information",
        "P2021/3532144": "Planned Works",
    }

    for reference, heading in sectionsByReference.items():
        if any(reference in line for line in lines):
            writeReportSection(lines, heading, reportOutput)

    for line in lines:
        if "Location:" in line:
            currentLocation = line.strip()

        time = permittedTime(line)
        if time is not None:
            times.append(time)

        COVIDIssues(line, reportOutput, filename, currentLocation)

        if "Longitude:" in line:
            longitude = float(line.split(":", 1)[1].strip())

        if "Latitude:" in line:
            latitude = float(line.split(":", 1)[1].strip())

    return times, longitude, latitude, hasCOVIDIssues