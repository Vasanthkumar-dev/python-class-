# text = ("the robot moved to the dock and the robot waited "
#           "for the next mission while the operator checked the plan")
# with open("report.txt", "w") as f:
#     f.write(text)
#
# freq = {}
# with open("report.txt") as f:
#     for line in f:
#         for word in line.lower().split():
#             word = word.strip(".,!?;:")
#             freq[word] = freq.get(word, 0) + 1

# for word in sorted(freq, key=freq.get, reverse=True)[:5]:
#     print(f"{word:<8} {freq[word]}")
#------------------------------------------------------------------
# with open("input.txt", "w") as f:
#     f.writelines(["Rover\n", "Alpha\n", "Zeta\n", "Beta\n"])
#
# with open("input.txt") as f:
#     lines = f.readlines()
# lines.sort()
#
# with open("sorted.txt", "w") as f:
#         f.writelines(lines)
#
# print(open("sorted.txt").read().splitlines())
#-----------------------------------------------------------------
# import os
#
# os.makedirs("logs", exist_ok=True)
# for day, errors in [("mon", 2), ("tue", 0), ("wed", 5)]:
#     with open(os.path.join("logs", day + ".log"), "w") as f:
#         for i in range(errors):
#             f.write("ERROR sensor timeout\n")
#         f.write("INFO mission complete\n")
#
# print("exists?", os.path.exists("logs"))
# print("files :", sorted(os.listdir("logs")))
#--------------------------------------------------------------------------------
from pathlib import Path

logs = Path("logs")
logs.mkdir(exist_ok=True)
(logs / "mon.log").write_text("ERROR a\nINFO b\n")
(logs / "tue.log").write_text("INFO c\n")
(logs / "notes.txt").write_text("not a log\n")

for p in sorted(logs.glob("*.log")):
    print(p.name, "| suffix:", p.suffix, "| lines:", len(p.read_text().splitlines()))

