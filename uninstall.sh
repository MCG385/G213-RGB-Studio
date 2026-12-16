#!/bin/bash
set -eu
sudo rm -f /etc/udev/rules.d/70-g213-rgb.rules
sudo udevadm control --reload-rules
echo 'Reconnect the keyboard to revoke the custom access rule.'
