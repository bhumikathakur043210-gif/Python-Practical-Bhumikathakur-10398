with open("log.txt", "w") as f:
    f.write("INFO Started\nERROR Failed\nWARNING Low memory\nINFO Completed")

with open("log.txt", "r") as f:
    data = f.readlines()

print("Total lines:", len(data))
print("INFO:", sum("INFO" in x for x in data))
print("ERROR:", sum("ERROR" in x for x in data))
print("WARNING:", sum("WARNING" in x for x in data))

with open("report.txt", "w") as f:
    f.writelines(data)

print("Report created")