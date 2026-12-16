# Changelog

## 2.2.1

- Detach the installed launcher from the calling terminal using a new process session and closed standard streams.
- Serialize instance startup with a private runtime directory and advisory lock.
- Terminal-close regression requires desktop hardware validation.

## 2.2.0

- Hide the window on close while animations continue.
- Reopen the existing instance from the launcher.
- Persist and restore the last profile.
- Optional background launch via desktop startup applications.
- Runtime validation pending.

## 2.1.0

- Native Debian package build with dependencies and scoped udev access.
- Desktop launcher, application icon and command-line entry point.
- GitHub Actions package builds, checksums and tag-triggered releases.
- Package installation validation pending.

## 2.0.0

- Five-zone color control and live preview.
- 18 animated or sensor-driven modes, plus static color, five-zone mode, off and custom wave (23 total modes).
- Brightness and speed controls, JSON profiles and scoped udev setup.
- Initial public source publication; G213 hardware operation confirmed by the project owner.

- Documented upstream keyboard compatibility and MIT license.
