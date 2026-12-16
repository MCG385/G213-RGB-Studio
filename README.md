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

## Keyboard compatibility

The application currently uses the G213-specific five-region protocol. Other models are supported by the upstream driver, not yet by this GUI.

| Model | Upstream CLI | Lighting capability | Studio status |
| --- | --- | --- | --- |
| G213 Prodigy | g213-led | Five RGB regions | Hardware-tested by project owner on Ubuntu |
| G410 Atlas Spectrum | g410-led | Per-key RGB | Planned / untested |
| G413 Carbon | g413-led | Global single-color intensity | Planned / untested |
| G512 Carbon | g512-led | Per-key RGB | Planned / untested |
| G513 Carbon | g513-led | Per-key RGB | Planned / untested |
| G610 Orion Brown / Red | g610-led | Per-key single-color intensity | Planned / untested |
| G810 Orion Spectrum | g810-led | Per-key RGB | Planned / untested |
| G815 LIGHTSYNC | g815-led | Per-key RGB | Planned / untested |
| G910 Orion Spark / Spectrum | g910-led | Per-key RGB | Planned / untested |
| G PRO (original supported model) | gpro-led | Per-key RGB | Planned / untested |

Source: [upstream compatibility list](https://github.com/MatMoul/g810-led) and [driver capability definitions](https://github.com/MatMoul/g810-led/blob/master/src/helpers/help.h). Other models require a model-specific backend and access configuration. Do not assume compatibility with newer variants sharing the same marketing name.

## Hardware validation

The project owner reports successful operation on a physical G213 under Ubuntu. Individual effect-by-effect results and other keyboard models have not been independently verified.

## Native desktop installation (2.2.1)

Download the Debian package from [Releases](https://github.com/MCG385/G213-RGB-Studio/releases) once a tagged release has been built, or build it locally:

```bash
git clone https://github.com/MCG385/G213-RGB-Studio.git
cd G213-RGB-Studio
bash packaging/build-deb.sh
sudo apt install ./dist/g213-rgb-studio_2.2.1_all.deb
```

Reconnect the keyboard, then launch **G213 RGB Studio** from the desktop application menu or run `g213-rgb-studio`. No terminal or root privileges are required for normal use. Remove with `sudo apt remove g213-rgb-studio`. If you previously used the legacy installer, run `bash uninstall.sh` to remove its separate access rule.

GitHub Actions builds packages on main and publishes release assets on new version tags. Package installation has not yet been hardware-tested.

## Legacy installation (Ubuntu / Debian)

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

The installed `g213-rgb-studio` launcher starts a detached process; closing the terminal should not stop animations. Closing the window hides it while software animations continue in the desktop session. Launch the application again to reopen the existing window. Use **Beenden** to fully exit. The last profile is saved under the XDG configuration directory. For optional login startup, add `g213-rgb-studio --background` to your desktop startup applications. This is a desktop-session background process, not a systemd service. Tray integration and automatic USB recovery are not implemented. Run it as your normal user, not root.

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

Version 2.0.0 source publication. Physical G213 operation confirmed by the project owner. The G213 has five lighting zones, not per-key RGB. Animation smoothness depends on driver and USB command throughput. Audio visualization, screen sampling and reactive typing are not implemented.

## Credits

Thanks to the maintainers and contributors of [g810-led](https://github.com/MatMoul/g810-led). This independent project is not affiliated with Logitech.

The Studio source is licensed under MIT; the separately installed g810-led driver retains its own license.
