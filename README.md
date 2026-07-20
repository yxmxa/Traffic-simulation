# 🚦 Smart Traffic Simulation

A Python-based Smart Traffic Simulation that demonstrates an adaptive traffic signal system using **Pygame**. The simulation manages a four-way intersection, generates vehicles dynamically, prioritizes emergency vehicles, and automatically adjusts traffic signals based on traffic density.

---

## 📌 Project Overview

Traditional traffic lights operate on fixed timers, which can cause unnecessary delays during uneven traffic conditions. This project implements a **smart traffic control algorithm** that monitors the number of vehicles waiting in each direction and allocates the green signal to the busiest lane. Emergency vehicles are given the highest priority to reduce response time.

The project provides a simple graphical interface for visualizing traffic flow and signal changes.

---

## ✨ Features

- 🚗 Random vehicle generation
- 🚦 Adaptive traffic signal control
- 🚑 Emergency vehicle priority
- 📊 Live traffic statistics
- 🎨 Graphical simulation using Pygame
- 📈 Average waiting time calculation
- 🖥️ Single-file implementation

---

## 🛠 Technologies Used

- Python 3.x
- Pygame

---

## 📂 Project Structure

```
SmartTrafficSimulation/
│
├── smart_traffic.py
└── README.md
```

## 🚦 How It Works

1. Vehicles are generated randomly in one of four directions.
2. Each vehicle joins a queue.
3. The traffic controller checks:
   - Number of waiting vehicles
   - Presence of emergency vehicles
4. The lane with the highest priority receives the green signal.
5. One vehicle passes through the intersection at regular intervals.
6. Statistics are updated continuously.

---

## 🧠 Smart Traffic Algorithm

```
IF emergency vehicle exists
       Give green signal to that lane
ELSE
       Count vehicles in all lanes
       Select lane with maximum vehicles
       Give green signal
END IF
```

---

## 📊 Simulation Statistics

The simulation displays:

- Total vehicles passed
- Average waiting time
- Current green signal
- Number of vehicles in each lane
- Emergency vehicles waiting

---

## 💻 User Interface

The simulation window contains:

- Four traffic lanes
- Traffic signal indicators
- Vehicle count for each lane
- Emergency vehicle count
- Traffic statistics dashboard

---

## 🔮 Future Enhancements

- AI-based traffic prediction
- Vehicle animation
- Multiple intersections
- Traffic camera integration
- Weather effects
- Road accidents simulation
- Emergency vehicle routing
- Database connectivity
- Web dashboard
- Machine learning optimization
- IoT traffic sensor support

---

## 📚 Concepts Used

- Object-Oriented Programming (OOP)
- Queues
- Greedy Algorithm
- Event Handling
- Simulation
- Pygame Graphics
- Adaptive Traffic Control


## 📸 Sample Output

```
North Vehicles : 8
East Vehicles  : 3
South Vehicles : 6
West Vehicles  : 2

Current Green Signal : North

Vehicles Passed : 35
Average Wait : 18.5 frames
```

---

## 🚀 Possible Applications

- Smart city traffic management
- Traffic engineering education
- Algorithm visualization
- Simulation-based learning
- AI traffic control research
