
# 🚗 OBD2 Smart Diagnostic

An open-source Python project for OBD-II vehicle diagnostics, fault code analysis, and engine data simulation.

## 🎯 Project Overview

OBD2 Smart Diagnostic aims to provide an accessible and extensible platform for automotive diagnostic software development.

The project combines diagnostic trouble code information, vehicle data simulation, and OBD-II communication modules.

## ✨ Features

- Diagnostic Trouble Code (DTC) database
- Fault code descriptions and possible causes
- Simulated engine sensor readings
- Simulated diagnostic trouble codes
- OBD-II scanner module using python-OBD
- Live vehicle data reading module
- Automated unit testing with GitHub Actions

## 🛠️ Technologies

- Python 3.11+
- python-OBD
- PySerial
- Colorama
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
│       └── main.yml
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

The current main application provides simulated diagnostic features.

## 🧪 Run Tests

```bash
python -m unittest discover -s tests -v
```

Automated tests are also configured through GitHub Actions.

## 🔌 OBD-II Support

The project includes an OBD-II scanner module based on the python-OBD library.

Real vehicle communication requires a compatible OBD-II adapter and a supported vehicle.

Hardware testing and full integration with the main application are still in development.

## 🤝 Contributing

Contributions are welcome!

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a Pull Request.

## 📜 License

This project is distributed under the license included in this repository.

## 👨‍💻 Maintainer

**Oussama Abida**

GitHub: [@oussamaabida](https://github.com/oussamaabida)

---

⭐ If you find this project interesting, consider giving it a star!
