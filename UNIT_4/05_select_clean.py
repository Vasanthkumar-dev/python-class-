# import pandas as pd
# df = pd.read_csv("fleet_log.csv")
#
# df["used"] = df["battery_start"] - df["battery_end"]
#
# print("Average battery used per type:")
# print(df.groupby("type")["used"].agg("mean").round(1))
#
# missions = df.groupby("robot_id")["robot_id"].agg("count")
#
# print("\nRobot with the most missions:")
# print(missions.idxmax())
#------------------------------------------------------------------
# import pandas as pd
#
# fleet = pd.read_csv("data/fleet_log.csv")
# drones = fleet[fleet["type"] == "drone"]
# print(len(drones), "drone missions")
# risky = fleet[(fleet["battery_end"] < 35) & (fleet["distance_m"] > 5000)]
# print(risky[["mission", "robot", "distance_m", "battery_end", "status"]])
#--------------------------------------------------------------------
# import pandas as pd
#
# fleet = pd.read_csv("data/fleet_log.csv")
# top = fleet.sort_values("distance_m", ascending=False).head(3)
# print(top[["mission", "robot", "distance_m"]])
# by_two = fleet.sort_values(["robot", "duration_min"]).head(4)
# print(by_two[["robot", "duration_min", "mission"]])
#----------------------------------------------------------------------
# import pandas as pd
#
# fleet = pd.read_csv("data/fleet_log.csv")
# print(fleet.isna().sum())
# print(fleet[fleet["battery_end"].isna()][["mission", "robot", "battery_end"]])
#---------------------------------------------------------------------------
# import pandas as pd
#
# log = pd.read_csv("data/mission_log.csv")
# b = log["battery_pct"]
# print("rows 8-10 raw        :", b.iloc[8:11].tolist())
# print("fillna(0)            :", b.fillna(0).iloc[8:11].tolist())
# print("fillna(mean)         :", b.fillna(b.mean()).round(1).iloc[8:11].tolist())
# print("ffill                :", b.ffill().iloc[8:11].tolist())
# print("interpolate          :", b.interpolate().round(2).iloc[8:11].tolist())
# print("dropna rows left     :", len(log.dropna()))
#-----------------------------------------------------------------------------
# import pandas as pd
#
# fleet = pd.read_csv("data/fleet_log.csv")
# print(fleet.groupby("robot")["distance_m"].mean().round(0))
# report = (fleet.groupby("robot")["distance_m"]
#           .sum()
#           .sort_values(ascending=False))
# print(report)
#--------------------------------------------------------
# import pandas as pd
#
# fleet = pd.read_csv("data/fleet_log.csv")
# per_day = fleet.groupby(["date", "type"])["distance_m"].sum().unstack()
# print(per_day)
# print(fleet["status"].value_counts())
#---------------------------------------------------------------
# import pandas as pd
#
# fleet = pd.read_csv("data/fleet_log.csv")
# fleet["battery_band"] = pd.cut(fleet["battery_end"], bins=[0, 35, 60, 100],
#                                labels=["critical", "low", "ok"])
# print(fleet["battery_band"].value_counts().sort_index())
#----------------------------------------------------------
# import pandas as pd
#
# fleet = pd.read_csv("data/fleet_log.csv")
# summary = fleet.groupby("robot")["distance_m"].agg(["count", "sum"])
# summary.to_csv("robot_summary.csv")
# print(open("robot_summary.csv").read())
# back = pd.read_csv("robot_summary.csv", index_col="robot")
# print(back.loc["D1", "sum"])
#--------------------------------------------------