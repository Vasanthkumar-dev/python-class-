# import pandas as pd
#
# s = pd.Series([10, 20 , 30], index = ["a", "b", "c"])
# print(s)
# print(s["b"], s.iloc[0])
# battery = pd.Series({"R1": 88, "R2": 64, "R3": 92}, name = "battery")
# print(battery[battery > 70])
# print(battery.mean())

# import pandas as pd
#
# fleet = pd.DataFrame({
#     "robot": ["R1", "R2", "R3"],
#     "battery": [88, 64, 92],
#     "speed": [0.6, 0.4, 0.8],
# })
# print(fleet)
# print("shape: ", fleet.shape)
# print("columns: ", list(fleet.columns))
# print(fleet["battery"])

# import pandas as pd
#
# robo_det = pd.DataFrame({
#     "robo_name": ["R1", "R2", "R3", "D1"],
#     "battery": [99, 64, 92, 43],
#     "speed": [0.6, 0.4, 0.8, 4.5]
# })
# print("shape: ", robo_det.shape)
# print("description:\n", robo_det["battery"].describe())
# print("mean speed: ", robo_det["speed"].mean()) 