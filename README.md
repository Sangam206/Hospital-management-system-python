# Hospital Management System 

A professional, feature-rich Hospital Management System built with Python and Tkinter. This project features both a robust Command Line Interface (CLI) and a modern, high-performance Graphical User Interface (GUI) designed for enterprise efficiency.

## Features

### Professional GUI
- **Dashboard Interface**: Real-time hospital occupancy and staff statistics.
- **Sidebar-Based Navigation**: Intuitive access to all management modules.
- **Modern Aesthetic**: Professional color palette and responsive layout.

### Management Modules
- **Doctor Management**: Register, view, update, and delete doctor profiles.
- **Patient Management**: Add patients, track symptoms, and manage assignments.
- **Smart Assignment**: Link patients to doctors based on medical needs.
- **Discharge System**: Streamlined process for patient recovery and record-keeping.
- **Comprehensive Reporting**: Detailed management reports on hospital staff and patients.

### Data & Persistence
- **Auto-Logging**: Patient lists and administrative reports are automatically exported to `.txt` files.
- **Headless Logic**: Refactored core logic allows for seamless CLI and GUI interaction.

## Installation & Setup

1. **Prerequisites**: Ensure you have Python 3.x installed.
2. **Clone the Project**:
   ```bash
   git clone [your-github-repo-url]
   cd "3 Partial Implementation of a Hospital Management System"
   ```
3. **Run the Application**:
   ```bash
   python Main.py
   ```

## Usage Guide

1. **Login**: 
   - Username: `admin`
   - Password: `123`
2. **Standard CLI**: Use the numeric menu (1-14) for classic console operations.
3. **Load GUI**: Enter **Option 15** to launch the premium modern interface.

## Project Structure
- `Main.py`: Application entry point and CLI menu.
- `Gui.py`: Premium Graphical User Interface implementation.
- `Admin.py`: Core administrative logic and data handling.
- `Doctor.py` / `Patient.py`: Scalable object-oriented data models.

## License
This project is developed for educational and professional demonstration purposes.
