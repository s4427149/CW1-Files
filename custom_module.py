def permittedTime(line, reportOutput):
    if "Times" in line:
        reportOutput.write(line)
        # line.split("Times:", 1)[1].strip()
        return line.split("Times:", 1)[1].strip()
    return None

def COVIDIssues(line, reportOutput):
    if "COVID" in line:
        reportOutput.write(line)
        # if "No COVID" in line:
        #     location(line, reportOutput)

def location(line, reportOutput):
    if "Location" in line:
        reportOutput.write(line)

def checkReference(line, reportOutput):
    if "Ref: P2021/3322141" in line:
        possessionInformation(line, reportOutput)
    if "Ref: P2021/3322144" in line:
        plannedWorks(line, reportOutput)

def possessionInformation(line, reportOutput):
    if "Possession Information" in line:
        reportOutput.write(line)

def plannedWorks(line, reportOutput):
    if "Planned Works" in line:
        reportOutput.write(line)

def search(file, reportOutput):
    times = []
    for line in file:
        time = permittedTime(line, reportOutput)
        if time is not None:
            times.append(time)

        COVIDIssues(line, reportOutput)
        location(line, reportOutput)
        checkReference(line, reportOutput)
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
