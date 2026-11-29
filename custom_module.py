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

    return times