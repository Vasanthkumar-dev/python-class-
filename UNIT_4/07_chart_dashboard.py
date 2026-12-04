import pandas as pd
import matplotlib.pyplot as plt
 
log = pd.read_csv("data/mission_log.csv")
fleet = pd.read_csv("data/fleet_log.csv")
fleet["used"] = fleet["battery_start"] - fleet["battery_end"]
 
fig, ax = plt.subplots(2, 2, figsize=(9, 6))
ax[0, 0].plot(log["t_s"] / 60, log["battery_pct"])
ax[0, 0].set_title("Battery (%) vs time (min)")
ax[0, 1].plot(log["x_m"], log["y_m"])
ax[0, 1].set_title("Trajectory (m)")
ax[1, 0].bar(*zip(*fleet.groupby("robot")["mission"].count().items()))
ax[1, 0].set_title("Missions per unit")
is_drone = fleet["type"] == "drone"
ax[1, 1].scatter(fleet["duration_min"], fleet["used"], c=is_drone, cmap="coolwarm")
ax[1, 1].set_title("Battery used vs duration")
fig.suptitle("Mission dashboard")
fig.tight_layout()
fig.savefig("dashboard.png", dpi=110)
print("saved dashboard.png")
#---------------------------------------------------------------------------------------------
import pandas as pd
import matplotlib.pyplot as plt
 
log = pd.read_csv("data/mission_log.csv")
fleet = pd.read_csv("data/fleet_log.csv")
fleet["used"] = fleet["battery_start"] - fleet["battery_end"]
 
fig, ax = plt.subplots(2, 2, figsize=(9, 6))
ax[0, 0].plot(log["t_s"] / 60, log["battery_pct"])
ax[0, 0].set_title("Battery (%) vs time (min)")
ax[0, 1].plot(log["x_m"], log["y_m"])
ax[0, 1].set_title("Trajectory (m)")
ax[1, 0].bar(*zip(*fleet.groupby("robot")["mission"].count().items()))
ax[1, 0].set_title("Missions per unit")
is_drone = fleet["type"] == "drone"
ax[1, 1].scatter(fleet["duration_min"], fleet["used"], c=is_drone, cmap="coolwarm")
ax[1, 1].set_title("Battery used vs duration")
fig.suptitle("Mission dashboard")
fig.tight_layout()
fig.savefig("dashboard.png", dpi=110)
print("saved dashboard.png")
#---------------------------------------------------------------------------------------------
import pandas as pd
import matplotlib.pyplot as plt
 
w = pd.read_csv("data/lab_weather.csv", parse_dates=["timestamp"])
w["temp_c"] = w["temp_c"].interpolate()
w["date"] = w["timestamp"].dt.date
daily = w.groupby("date").agg(t_min=("temp_c", "min"), t_max=("temp_c", "max"),
                              rain=("rain_mm", "sum"))
 
fig, ax = plt.subplots(3, 1, figsize=(8, 8))
ax[0].plot(w["timestamp"], w["temp_c"], linewidth=0.8)
ax[0].set_title("Hourly temperature (C)")
ax[1].fill_between(daily.index, daily["t_min"], daily["t_max"], alpha=0.4)
ax[1].set_title("Daily min-max temperature (C)")
ax[2].bar(daily.index, daily["rain"], color="tab:blue")
ax[2].set_title("Daily rain (mm)")
for a in ax:
    a.tick_params(axis="x", labelrotation=30)
fig.tight_layout()
fig.savefig("weather_dashboard.png", dpi=110)
print("saved weather_dashboard.png")
#---------------------------------------------------------------------------------------------

