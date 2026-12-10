#!/bin/bash
# Install omarchy-framework-fan. User part needs no root; ./install.sh --system prints the
# root commands (a systemd unit and a polkit rule) to run yourself.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
if [[ ${1:-} == --system ]]; then
  # The rule is written here first: piping into `sudo tee` breaks when sudo asks for a password.
  mkdir -p "$here/build"
  sed "s/@USER@/$USER/g" "$here/system/50-omarchy-framework-fan.rules.in" >"$here/build/50-omarchy-framework-fan.rules"
  cat <<CMD
sudo install -m 0644 "$here/system/omarchy-framework-fan@.service" /etc/systemd/system/ && sudo install -m 0644 "$here/build/50-omarchy-framework-fan.rules" /etc/polkit-1/rules.d/ && sudo systemctl daemon-reload
CMD
  exit 0
fi
command -v framework_tool >/dev/null || echo "note: needs framework_tool: omarchy pkg add framework-system" >&2
mkdir -p ~/.local/bin
ln -sfn "$here/bin/omarchy-framework-fan" ~/.local/bin/omarchy-framework-fan
for hook in theme-set post-boot; do
  mkdir -p ~/.config/omarchy/hooks/$hook.d
  ln -sfn "$here/hooks/$hook.d/50-framework-fan" ~/.config/omarchy/hooks/$hook.d/50-framework-fan
done
echo "installed; root part: ./install.sh --system"
