 <div align="center">

# TrueClock – Free All-in-One Desktop Clock & Productivity App

### Make Every Second Count. Keep Your Day in Sync.

A modern, free, and open-source desktop clock for Windows, Linux, and macOS. Manage your time, organize daily tasks, set alarms, track productivity, and stay connected to time around the world — all from one beautiful desktop application.

[**Download TrueClock**](https://github.com/farhan-DevCraft/TrueClock/releases) · [**Explore Features**](#-features) · [**Report a Bug**](https://github.com/farhan-DevCraft/TrueClock/issues) · [**Contribute**](#-contributing)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![PySide6](https://img.shields.io/badge/GUI-PySide6-green?logo=qt)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![License](https://img.shields.io/badge/License-MIT-blue.svg)

</div>

---

## 👋 What Is TrueClock?

Your desktop clock should do more than just show the time.

**TrueClock** is a free, open-source desktop clock and time management application designed to bring your everyday productivity tools together in one place.

Instead of switching between multiple applications for alarms, timers, calendars, stopwatches, and task lists, TrueClock gives you everything in a single, clean, and customizable interface.

Whether you're working, studying, managing daily routines, tracking activities, or coordinating with people in different time zones, TrueClock helps you stay organized and make better use of your time.

Built with Python and PySide6, TrueClock delivers a native desktop experience with useful features, flexible settings, and local data storage.

**One application. Multiple tools. Better time management.**

## ✨ Features

TrueClock combines essential timekeeping utilities and productivity features into one desktop application.

### 🕒 Digital & Analog Clock

Keep track of time with two complementary clock displays.

- Large and readable digital clock.
- Custom-designed analog clock.
- Smooth sweeping second hand.
- 12-hour and 24-hour time formats.
- Optional seconds display.
- Current date and weekday information.

### 📅 Interactive Calendar

Keep your schedule and dates within reach.

- Monthly calendar view.
- Previous and next month navigation.
- Highlighted current date.
- Interactive date selection.
- Automatic date updates.

### ⏱️ Countdown Timer

Stay focused and manage time more effectively.

- Custom countdown durations.
- Quick time presets.
- Start, pause, and resume controls.
- Time extension options.
- Visual progress indicator.
- Completion notifications and audio alerts.

Perfect for studying, focused work sessions, workouts, cooking, and everyday reminders.

### ⏲️ Precision Stopwatch

Measure elapsed time and track individual activities.

- Centisecond time display.
- Start, pause, and reset controls.
- Unlimited lap recording.
- Lap time comparison.
- Fastest and slowest lap highlighting.

### 🔔 Smart Alarm Clock

Create alarms that fit your daily routine.

- Multiple independent alarms.
- Custom alarm labels.
- Repeating weekday schedules.
- Snooze functionality.
- Configurable alarm sounds.
- Six built-in audio files.
- Support for custom local audio files.
- Configurable alert duration.

### 🌍 World Clock

Stay connected with different time zones.

- Multiple city entries.
- IANA time-zone support.
- Automatic UTC offset handling.
- Daylight-saving time awareness through the time-zone database.
- Relative day indicators.

Useful for international teams, remote workers, travelers, and anyone communicating across different countries.

### ✅ Task Management

Keep your everyday responsibilities organized without opening another application.

- Create and manage tasks.
- Edit and delete existing tasks.
- Task categories and priorities.
- Optional due dates.
- Search and status filtering.
- Active and confirmed task views.
- Daily recurring tasks.
- Configurable daily reset times.
- Automatic task cleanup.
- Configurable confirmation retention periods.
- Persistent local task storage.

TrueClock's task manager is designed to make daily planning straightforward and practical.

### 🎨 Themes & Personalization

Make TrueClock feel right at home on your desktop.

- Light theme.
- Dark theme.
- Multiple accent color presets.
- Customizable time formats.
- Configurable clock display options.
- Personalized application settings.

### 🖥️ System Tray Integration

Keep TrueClock available without keeping its main window open.

- Minimize to the system tray.
- Restore the existing application window.
- Background operation.
- Alarm and timer availability while the window is hidden.
- Single-instance support.

---

## 📸 Screenshots

Take a closer look at the TrueClock interface.

### Desktop Clock & Calendar

![TrueClock desktop clock with analog clock, digital time, and calendar](screenshots/Clock.webp)

### Stopwatch

![TrueClock stopwatch with lap recording](screenshots/clock-stopwatch.webp)

---

## 💡 Why Choose TrueClock?

There are plenty of clock applications out there. TrueClock aims to bring the most useful everyday tools together without making things unnecessarily complicated.

**Here's what makes it different:**

- **Free and Open Source:** No paid subscription required.
- **All-in-One Experience:** Clock, calendar, alarms, timer, stopwatch, world clock, and task manager in one application.
- **Cross-Platform:** Designed for Windows, Linux, and macOS.
- **Offline-Friendly:** Core features work without requiring a permanent internet connection.
- **Local Data Storage:** Your application data is stored locally by default.
- **Customizable Interface:** Personalize themes, accent colors, and time formats.
- **No Microsoft Store Required:** Install through standalone release packages or run from source.
- **Built with Python:** A modular and maintainable application architecture.

TrueClock focuses on one simple idea: make everyday time management easier.

---

## 📥 Download & Installation

Ready to try TrueClock?

Visit the official GitHub Releases page to find available downloads for your operating system.

### Available Platforms

| Operating System | Package |
|---|---|
| Windows 10 / 11 / LTSC | Standalone Windows application |
| Linux | Standalone Linux application |
| macOS | macOS application package, when published |

**Download:** [TrueClock – Official Releases](https://github.com/farhan-DevCraft/TrueClock/releases)

Choose the appropriate package from the release assets and follow the included instructions.

---

## 🚀 Run From Source

Want to explore the source code, develop new features, or run the latest project version?

Getting started is simple.

### Requirements

- Python 3.10 or newer.
- PySide6.
- Dependencies listed in `requirements.txt`.

### 1. Clone the Repository

```bash
git clone https://github.com/farhan-DevCraft/TrueClock.git
cd TrueClock
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**

```powershell
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Launch TrueClock

```bash
python main.py
```

That's it! TrueClock should now open on your desktop.

---

## 🏗️ Technology Stack

TrueClock is built with modern Python desktop development technologies.

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| PySide6 | Graphical user interface |
| Qt Widgets | Native desktop UI components |
| QPainter | Custom clock and visual components |
| JSON | Local data persistence |
| zoneinfo | Time-zone handling |
| PyInstaller | Standalone application packaging |
| GitHub Actions | Automated build and release workflows |

### Architecture

The project follows a modular architecture to keep its code organized and maintainable.

- **Application Layer:** Entry point, initialization, and application lifecycle.
- **Configuration Layer:** Settings, preferences, and platform-specific paths.
- **Service Layer:** Clock, alarm, timer, stopwatch, world clock, and task logic.
- **Presentation Layer:** PySide6 windows, views, dialogs, and custom widgets.
- **Storage Layer:** JSON persistence, atomic writes, and backup recovery.

---

## 📂 Project Structure

```text
TrueClock/
├── main.py
├── requirements.txt
├── LICENSE
├── README.md
│
├── app/
│   ├── config.py
│   ├── storage.py
│   ├── models.py
│   ├── theme.py
│   ├── audio.py
│   ├── linux_integration.py
│   ├── single_instance.py
│   │
│   ├── service/
│   │   ├── clock_service.py
│   │   ├── alarm_service.py
│   │   ├── timer_service.py
│   │   ├── stopwatch_service.py
│   │   ├── task_service.py
│   │   └── world_clock.py
│   │
│   └── ui/
│       ├── main_window.py
│       ├── clock_view.py
│       ├── timer_view.py
│       ├── stopwatch_view.py
│       ├── alarms_view.py
│       ├── tasks_view.py
│       ├── world_clock_view.py
│       └── settings_view.py
│
├── audio/
├── screenshots/
│
└── .github/
    └── workflows/
        └── build.yml
```

---

## 💾 Data Storage & Privacy

TrueClock is designed with local-first data storage.

Your settings, alarms, and tasks are stored on your own computer rather than requiring an online account or cloud synchronization service.

The application supports:

- Local JSON-based storage.
- Configurable data directory.
- Atomic file writing.
- Backup-based recovery.
- Separate storage for different types of application data.

You can also configure a custom storage location, including a mounted drive.

**A small recommendation:** If you use an external drive for your data, make sure it is mounted and writable before starting TrueClock. Keep regular backups of important files.

---

## 🔧 Troubleshooting

### Application Does Not Start

Make sure your virtual environment is activated and all dependencies are installed.

```bash
pip install -r requirements.txt
python main.py
```

### Missing Time-Zone Information

Install the time-zone database package:

```bash
pip install --upgrade tzdata
```

### Linux Display Problems

Qt platform dependencies may vary depending on your Linux distribution and desktop environment.

For troubleshooting an X11 session, try:

```bash
QT_QPA_PLATFORM=xcb python main.py
```

### Storage Directory Is Unavailable

Check that your configured storage drive is mounted, unlocked, and writable.

If you're using a removable drive, reconnect it before accessing its stored data.

### Corrupted Configuration

Close TrueClock before modifying configuration files. Back up your application data directory before attempting any manual recovery.

---

## 🤝 Contributing

TrueClock is an open-source project, and contributions are always welcome!

Whether you're a Python developer, Linux enthusiast, UI designer, tester, or simply someone with a good idea, your feedback can help make TrueClock better.

You can contribute by:

- Reporting bugs.
- Suggesting new features.
- Improving documentation.
- Testing the application on different platforms.
- Improving the user interface.
- Submitting pull requests.

For major changes, please open an issue first so we can discuss the idea.

**Repository:** https://github.com/farhan-DevCraft/TrueClock

---

## 🗺️ Roadmap & Future Improvements

TrueClock is continuously evolving.

The project's GitHub Issues and Pull Requests are the best places to follow ongoing development, discuss ideas, and see planned improvements.

Have an idea? We'd love to hear it!

- [GitHub Issues](https://github.com/farhan-DevCraft/TrueClock/issues)
- [GitHub Pull Requests](https://github.com/farhan-DevCraft/TrueClock/pulls)

---

## 📄 License

TrueClock is distributed under the **MIT License**.

You are free to use, modify, distribute, and contribute to the project according to the terms of the license.

See the [LICENSE](LICENSE) file for more information.

---

## ⭐ Support TrueClock

If you find TrueClock useful, please consider giving the repository a star ⭐.

It helps other people discover the project and motivates continued development.

Every star, bug report, suggestion, and contribution is appreciated!

---

<div align="center">

### TrueClock – Make Every Second Count.

**A free, open-source desktop clock and productivity application for Windows, Linux, and macOS.**

Made with ❤️ by [Farhan DevCraft](https://github.com/farhan-DevCraft)

[GitHub Repository](https://github.com/farhan-DevCraft/TrueClock) · [Releases](https://github.com/farhan-DevCraft/TrueClock/releases)

</div>

