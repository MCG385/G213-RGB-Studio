# G213 RGB Studio

**Custom five-zone RGB lighting for the Logitech G213 on Linux.**

A lightweight Python/Tkinter desktop controller powered by the [g810-led](https://github.com/MatMoul/g810-led) driver. No background cloud service or repeated sudo prompts required after device access is configured.

## Features

- 23 lighting modes, including static colors and off
- Five independently selectable zones and live color preview
- Adjustable brightness and animation speed
- Save and load JSON profiles
- CPU usage and temperature visualization
- German-language dark desktop interface

## Effects

| Category | Modes |
| --- | --- |
| Static | Solid, five zones, off |
| Ambient | Rainbow Flow, Ocean, Aurora, Sunset, Lava, Ice |
| Motion | Knight Rider, Scanner, Comet, custom wave |
| Pulse | Breathing, Heartbeat, Nuclear |
| Dynamic | Fire, Police, Thunderstorm, Casino, Cyberpunk |
| System | CPU usage, CPU temperature |

Flashing effects may be unsuitable for photosensitive users.

## Installation (Ubuntu / Debian)

Connect your G213 and run:

```bash
git clone https://github.com/MCG385/G213-RGB-Studio.git
cd G213-RGB-Studio
bash install.sh
```

The installer installs Python Tkinter and g810-led and adds a device-specific udev rule for USB ID 046d:c336. Administrator authentication is needed for setup only. Reconnect the keyboard afterwards. The rule grants the active local session access to the matching USB and hidraw devices; it does not change sudoers.

## Usage

```bash
python3 G213-RGB-Studio.py
```

Choose an effect and click **Start / Anwenden**. Click a preview zone to set its color. Use **Stopp** to freeze the animation, **Aus** to turn lighting off, and the profile buttons to save or load settings.

Keep the application open for software animations. Run it as your normal user, not root.

## Troubleshooting

- Driver missing: check `command -v g213-led`.
- Permission denied: reconnect the keyboard after installation and ensure you are in an active local desktop session.
- Device not detected: check `lsusb -d 046d:c336`.
- Unsupported zone commands: check `g213-led --help` and your installed driver version.
- CPU temperature requires a supported Linux hwmon sensor.
- If APT reports broken dependencies, repair your package installation before running the installer.

## Removal

```bash
bash uninstall.sh
```

Reconnect the keyboard. This removes the custom access rule but leaves installed dependencies intact.

## Limitations and status

Version 2.0.0 source publication. Physical hardware validation is pending. The G213 has five lighting zones, not per-key RGB. Animation smoothness depends on driver and USB command throughput. Audio visualization, screen sampling and reactive typing are not implemented.

## Credits

Thanks to the maintainers and contributors of [g810-led](https://github.com/MatMoul/g810-led). This independent project is not affiliated with Logitech.

A source license has not yet been selected.
