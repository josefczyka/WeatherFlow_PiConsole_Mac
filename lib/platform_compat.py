"""Platform-specific helpers used by the WeatherFlow PiConsole runtime."""

import platform


LINUX_HARDWARE = {'Pi5', 'Pi4', 'Pi3', 'PiB', 'Linux'}


def system_name():
    return platform.system()


def is_windows():
    return system_name() == 'Windows'


def is_linux():
    return system_name() == 'Linux'


def is_macos():
    return system_name() == 'Darwin'


def uses_linux_graphics_backend(hardware):
    return hardware in LINUX_HARDWARE


def supports_power_controls():
    return is_linux()


def twelve_hour_time_format(include_minutes=True, include_seconds=False, lowercase_meridiem=False):

    """Return a portable 12-hour strftime pattern for the current platform."""

    if include_seconds:
        time_format = '%I:%M:%S'
    elif include_minutes:
        time_format = '%I:%M'
    else:
        time_format = '%I'

    if not is_windows():
        time_format = '%-' + time_format[1:]

    if lowercase_meridiem and is_linux():
        meridiem = '%P'
    else:
        meridiem = '%p'

    return time_format + ' ' + meridiem
