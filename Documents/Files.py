Files = [
    "playload.exe",
    "notes.txt",
    "malware.zip",
    "read.md"
    ]
Files.append("keylogger.txt")
Files[1] = "credentials.txt"
Files.remove("read.md")
Files.insert(1,"hashdump.log")
print (Files)