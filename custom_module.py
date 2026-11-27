def permittedTime(line):
    if "Times" in line:
        return line.split("Times:", 1)[1].strip()
    return None

def COVIDIssues(line, reportOutput, filename, currentLocation):
    if "No COVID Issues" in line:
        reportOutput.write('No COVID issues in ' + filename + '\n')
        print()
    elif "COVID Issues" in line:
        reportOutput.write("\nCOVID issues in " + filename + '\n' + currentLocation + '\n')
        # reportOutput.write(line)
        # if "No COVID" in line:
        #     location(line, reportOutput)

def location(line, reportOutput):
    if "Location" in line:
        reportOutput.write('\nCOVID Issues in' + line)

def checkReference(line):
    if "Ref: P2021/3322141" in line:
        possessionInformation()
    if "Ref: P2021/3322144" in line:
        plannedWorks()

def possessionInformation(line, reportOutput):
    if "Possession Information" in line:
        reportOutput.write(line)

def plannedWorks(line, reportOutput):
    if "Planned Works" in line:
        reportOutput.write(line)   

def search(file, reportOutput, filename):
    times = []
    currentLocation = ""
    for line in file:
        if "Location:" in line:
            currentLocation = line.strip()

        time = permittedTime(line)
        if time is not None:
            times.append(time)

        COVIDIssues(line, reportOutput, filename, currentLocation)
        # location(line, reportOutput)
        checkReference(line)
        # possessionInformation(line, reportOutput)
        # plannedWorks(line, reportOutput)
    return times

# capturing = False

# for line in file:
#     if "Possession Information" in line:
#         capturing = True
#         reportOutput.write(line)
#         continue

#     if capturing:
#         if not line.strip():
#             capturing = False
#         else:
#             reportOutput.write(line)
