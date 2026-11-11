from reachy_mini import ReachyMini

# Verbindung zum laufenden Daemon auf dem Roboter
with ReachyMini() as mini:
    print("Mit Reachy Mini verbunden!")

    # Antennen wackeln lassen
    print("Antennen bewegen...")
    mini.goto_target(antennas=[0.5, -0.5], duration=0.5)
    mini.goto_target(antennas=[-0.5, 0.5], duration=0.5)
    mini.goto_target(antennas=[0, 0], duration=0.5)

    print("Fertig!")