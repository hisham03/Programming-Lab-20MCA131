f1 = open(r"D:\vyshnav\python\CO5\sample", "r")
f2 = open(r"D:\vyshnav\python\CO5\output", "w")
i = 1

for line in f1:
    if i % 2 != 0:
        f2.write(line)
    i += 1

f1.close()
f2.close()

print("Odd lines copied successfully")