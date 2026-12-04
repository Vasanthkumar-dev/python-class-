import pandas as pd
import matplotlib.pyplot as plt
 
log = pd.read_csv("data/mission_log.csv")
plt.figure(figsize=(7, 3.5))
plt.plot(log["t_s"] / 60, log["battery_pct"], marker="o", markersize=3,
         label="R1 battery")
plt.axhline(20, color="red", linestyle="--", label="low-battery limit")
plt.xlabel("time (min)")
plt.ylabel("battery (%)")
plt.title("Battery during patrol")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("battery_line.png", dpi=120)
print("saved battery_line.png")
#---------------------------------------------------------------------------------------------
import pandas as pd
import matplotlib.pyplot as plt
 
log = pd.read_csv("data/mission_log.csv")
plt.figure(figsize=(5, 5))
sc = plt.scatter(log["x_m"], log["y_m"], c=log["speed_mps"], cmap="viridis", s=18)
plt.plot(log["x_m"].iloc[0], log["y_m"].iloc[0], "g^", markersize=12, label="start")
plt.plot(log["x_m"].iloc[-1], log["y_m"].iloc[-1], "rs", markersize=10, label="end")
plt.colorbar(sc, label="speed (m/s)")
plt.xlabel("x (m)"); plt.ylabel("y (m)")
plt.title("Patrol trajectory")
plt.axis("equal"); plt.legend()
plt.tight_layout()
plt.savefig("trajectory.png", dpi=120)
print("saved trajectory.png")
#---------------------------------------------------------------------------------------------
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
 
fleet = pd.read_csv("data/fleet_log.csv")
per_robot = fleet.groupby("robot")["distance_m"].sum() / 1000
rng = np.random.default_rng(3)
noise = rng.normal(25.0, 1.5, 300)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 3.5))
ax1.bar(per_robot.index, per_robot.values, color="tab:blue")
ax1.set_title("Distance per unit"); ax1.set_ylabel("km")
ax2.hist(noise, bins=20, color="tab:orange", edgecolor="black")
ax2.set_title("Sensor noise distribution"); ax2.set_xlabel("temperature (C)")
fig.tight_layout()
fig.savefig("bar_hist.png", dpi=120)
print("saved bar_hist.png")
#---------------------------------------------------------------------------------------------
