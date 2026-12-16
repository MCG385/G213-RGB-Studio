#!/bin/bash
set -eu
sudo apt install python3-tk g810-led usbutils
lsusb -d 046d:c336 >/dev/null || { echo 'Connect your G213 first'; exit 1; }
sudo tee /etc/udev/rules.d/70-g213-rgb.rules >/dev/null <<'RULE'
SUBSYSTEM=="usb", ATTR{idVendor}=="046d", ATTR{idProduct}=="c336", TAG+="uaccess"
SUBSYSTEM=="hidraw", ATTRS{idVendor}=="046d", ATTRS{idProduct}=="c336", TAG+="uaccess"
RULE
sudo udevadm control --reload-rules
echo 'Reconnect your keyboard.'
