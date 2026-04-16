# 🔥 Flow Rule Timeout Manager (SDN Project)

## 📌 Overview
This project implements a **dynamic flow rule timeout management system** using Software Defined Networking (SDN).

Traditional networks use fixed timeouts for flow rules, which can lead to:
- Inefficient flow table usage
- Increased controller overhead
- Poor handling of dynamic traffic

This project solves that by **adapting flow timeouts based on real-time traffic behavior**.

---

## ⚙️ Technologies Used
- Mininet (Network Emulator)
- POX Controller
- OpenFlow 1.0
- Python

---

## 🧠 Key Features

### ✅ Dynamic Timeout Adjustment
- Idle timeout increases with traffic intensity
- Low-traffic flows expire quickly
- High-traffic flows persist longer

### 📊 Traffic Rate-Based Logic
- Timeout is based on packet rate (packets/sec), not just count
- Adapts to burst traffic patterns

### 🚨 High Traffic Detection
- Detects unusually high traffic (DoS-like behavior)
- Assigns higher timeout to stabilize flow handling

### 🎯 Efficient Flow Table Usage
- Reduces unnecessary flow entries
- Minimizes controller-switch communication

---

## 🔄 How It Works

1. Packet arrives at switch
2. If no matching flow → PacketIn sent to controller
3. Controller:
   - Tracks flow statistics (count, rate)
   - Calculates optimal timeout
4. Flow rule installed with dynamic timeout
5. Switch handles future packets without controller

---

## 🧪 Setup & Execution

### 1️⃣ Run POX Controller
```bash
cd pox
./pox.py misc.flow_timeout_manager
