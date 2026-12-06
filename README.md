# 🚗 OBD2 Smart Diagnostic

An open-source Python project for vehicle diagnostics, OBD-II communication, diagnostic trouble code analysis, and engine data simulation.

## 🎯 Project Overview

OBD2 Smart Diagnostic is an extensible automotive diagnostic project designed to explore vehicle communication, fault detection, and live engine monitoring.

The project combines a diagnostic trouble code database, a vehicle simulator, and an OBD-II scanner module.

Our goal is to build a reliable and accessible platform for automotive diagnostics and open-source collaboration.

## ✨ Features

- Diagnostic Trouble Code (DTC) database
- Fault descriptions and possible causes
- Generic diagnostic trouble code support
- Simulated engine sensor readings
- Simulated diagnostic trouble codes
- OBD-II communication using python-OBD
- Real vehicle fault code reading
- Live vehicle sensor data reading
- Connection and error handling
- Automated unit testing
- GitHub Actions integration

## 🛠️ Technologies

- Python 3.11+
- python-OBD
- PySerial
- Colorama
- unittest
- GitHub Actions

## 📁 Project Structure

```text
OBD2-Smart-Diagnostic/
│
├── main.py
├── obd_scanner.py
├── dtc_database.py
├── live_data.py
├── simulator.py
├── requirements.txt
│
├── tests/
│   ├── test_dtc_database.py
│   ├── test_simulator.py
│   ├── test_live_data.py
│   └── test_obd_scanner.py
│
├── docs/
│   └── installation.md
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
└── LICENSE
```

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/oussamaabida/OBD2-Smart-Diagnostic.git
```

Enter the project directory:

```bash
cd OBD2-Smart-Diagnostic
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## ▶️ Run the Application

```bash
python main.py
```

The application provides two diagnostic approaches:

### Simulation Mode

- Simulated live engine data
- Simulated diagnostic trouble codes
- DTC database browsing

### Real OBD-II Mode

- Connect to a compatible OBD-II adapter
- Read vehicle diagnostic trouble codes
- Read supported live sensor parameters
- Disconnect from the vehicle

**Note:** Real vehicle communication requires compatible hardware and a supported vehicle. Hardware validation is still required.

## 📊 Supported Live Parameters

The current implementation includes:

- Engine RPM
- Vehicle Speed
- Coolant Temperature
- Engine Load
- Throttle Position
- Intake Air Temperature

Actual availability depends on the vehicle and its supported OBD-II commands.

## 🧪 Run Tests

Run the automated test suite:

```bash
python -m unittest discover -s tests -v
```

The project uses mocked OBD-II connections for automated testing, so a physical vehicle is not required to run the unit tests.

## 🔌 Hardware Requirements

For real vehicle diagnostics:

- Compatible OBD-II adapter
- Supported OBD-II vehicle
- Appropriate USB, Bluetooth, or serial connection
- Python dependencies installed

Hardware compatibility depends on the adapter and operating system.

## 🤝 Contributing

Contributions are welcome!

We encourage developers to help improve:

- DTC database coverage
- OBD-II communication
- Live sensor monitoring
- Testing and reliability
- Documentation

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a Pull Request.

## 📜 License

This project is distributed under the license included in this repository.

## 👨‍💻 Maintainer

**Oussama Abida**

GitHub: [@oussamaabida](https://github.com/oussamaabida)

---

⭐ If you find this project interesting, consider giving it a star!
