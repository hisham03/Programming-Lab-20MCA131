file = open(r"D:\vyshnav\python\CO5\sample")
lines = []

for line in file:
    lines.append(line.strip())

file.close()
print(lines)