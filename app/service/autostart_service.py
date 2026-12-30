from pathlib import Path
import os
import platform
import subprocess
import sys


class AutostartService:
    APP_NAME = "TrueClock"
    DESKTOP_FILE_NAME = "trueclock.desktop"

    @staticmethod
    def _launch_command():
        if getattr(sys, "frozen", False):
            return [str(Path(sys.executable).resolve())]

        script = Path(sys.argv[0]).resolve()
        executable = sys.executable

        # Avoid opening a console window on Windows.
        if platform.system() == "Windows":
            pythonw = Path(executable).with_name("pythonw.exe")
            if pythonw.exists():
                executable = str(pythonw)

        return [executable, str(script)]

    @staticmethod
    def _desktop_quote(value):
        """Quote one argument using the freedesktop Desktop Entry Exec rules."""
        value = str(value)
        value = value.replace("\\", "\\\\")
        value = value.replace('"', '\\"')
        value = value.replace("`", "\\`")
        value = value.replace("$", "\\$")
        return f'"{value}"'

    @staticmethod
    def _linux_config_home():
        """Return an absolute XDG config directory, falling back per the spec."""
        configured = os.environ.get("XDG_CONFIG_HOME", "").strip()
        if configured:
            path = Path(configured).expanduser()
            if path.is_absolute():
                return path
        return Path.home() / ".config"

    @classmethod
    def set_enabled(cls, enabled: bool):
        system = platform.system()

        if system == "Windows":
            cls._set_windows(enabled)
        elif system == "Linux":
            cls._set_linux(enabled)
        else:
            raise OSError(f"Autostart is not supported on {system}")

    @classmethod
    def _set_windows(cls, enabled):
        import winreg

        key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
        with winreg.OpenKey(
            winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_SET_VALUE
        ) as key:
            if enabled:
                command = subprocess.list2cmdline(cls._launch_command())
                winreg.SetValueEx(
                    key, cls.APP_NAME, 0, winreg.REG_SZ, command
                )
            else:
                try:
                    winreg.DeleteValue(key, cls.APP_NAME)
                except FileNotFoundError:
                    pass

    @classmethod
    def _set_linux(cls, enabled):
        autostart_dir = cls._linux_config_home() / "autostart"
        desktop_file = autostart_dir / cls.DESKTOP_FILE_NAME

        if not enabled:
            desktop_file.unlink(missing_ok=True)
            return

        command = " ".join(
            cls._desktop_quote(arg) for arg in cls._launch_command()
        )

        # Do not add a Path= key: the application may have been enabled from
        # an arbitrary terminal working directory, and Path has different
        # escaping rules from Exec. TrueClock uses absolute resource paths.
        content = f"""[Desktop Entry]
Type=Application
Version=1.0
Name=TrueClock
Comment=Precision time and task manager
Exec={command}
Terminal=false
X-GNOME-Autostart-enabled=true
"""

        autostart_dir.mkdir(parents=True, exist_ok=True)
        desktop_file.write_text(content, encoding="utf-8")
        desktop_file.chmod(0o755)

    @classmethod
    def is_enabled(cls):
        system = platform.system()

        if system == "Linux":
            return (
                cls._linux_config_home()
                / "autostart"
                / cls.DESKTOP_FILE_NAME
            ).is_file()

        if system == "Windows":
            import winreg

            key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
            try:
                with winreg.OpenKey(
                    winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_QUERY_VALUE
                ) as key:
                    winreg.QueryValueEx(key, cls.APP_NAME)
                    return True
            except FileNotFoundError:
                return False

        return False
