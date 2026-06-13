# IoT Vehicle Tracking & Theft Prevention System

## 📌 Project Overview

This project is a Python-based simulation of an IoT Vehicle Tracking & Theft Prevention System. It monitors the vehicle's location using simulated GPS coordinates, checks whether the vehicle is inside a predefined safe zone (Geofence), and generates alerts when the vehicle moves outside the allowed area.

The project demonstrates the basic concepts of IoT, GPS Tracking, Geofencing, Vehicle Monitoring, and Theft Detection.

---

## 🎯 Objectives

* Track vehicle location in real time.
* Simulate GPS coordinates.
* Detect vehicle movement outside a safe zone.
* Generate theft alerts.
* Store location history in CSV format.
* Provide Google Maps links for tracked locations.

---

## 🛠 Technologies Used

* Python 3
* CSV File Handling
* Datetime Module
* Random Module
* GPS Coordinate Simulation

---

## 📂 Project Structure

IoT-Vehicle-Tracking-System/

├── main.py

├── vehicle_log.csv

├── README.md

└── screenshots/

---

## ⚙️ Features

* Simulated GPS Tracking
* Geofence Detection
* Theft Alert Generation
* Google Maps URL Generation
* Location History Logging
* Beginner-Friendly IoT Workflow

---

## 🔄 Project Workflow

GPS Coordinates (Simulated)

↓

Python Program

↓

Geofence Check

↓

Theft Detection

↓

CSV Logging

↓

User Monitoring

---

## 🚨 Theft Detection Logic

A safe location is predefined in the system.

If the vehicle remains inside the geofence:

Status = SAFE

If the vehicle moves outside the geofence:

Status = THEFT ALERT

---

## 📍 Sample Output

Time: 2026-06-13 10:30:15

Latitude: 21.1458

Longitude: 79.0882

Status: SAFE

Google Maps:
https://maps.google.com/?q=21.1458,79.0882

---

## 📊 Future Improvements

* ESP32 Integration
* Real GPS Module Support
* Blynk Dashboard Integration
* MQTT Communication
* SMS Alerts using GSM Module
* Mobile Application
* Route History Visualization

---

## 💡 Applications

* Personal Vehicle Security
* School Bus Monitoring
* Fleet Tracking
* Logistics Management
* Delivery Vehicle Monitoring

---

## 👨‍💻 Author

Dhanashri Patil

Electronics & Telecommunication Engineering Student

IoT Course Project

---

## 📜 License

This project is developed for educational and learning purposes.
