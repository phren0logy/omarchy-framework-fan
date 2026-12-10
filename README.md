# omarchy-framework-fan

> **Archived.** Use [omacom/omarchy#4593](https://github.com/omacom/omarchy/pull/4593) instead: it
> brings theme-following fan colour into Omarchy itself, and is more complete (sudoers wrapper,
> migration, per-theme overrides, calibration). This repo stays as a record of the gradient and
> saturation ideas offered there.

Lights the Framework Desktop's ARGB fan (the Cooler Master 120 mm fan with 8 LEDs) in your
[Omarchy](https://omarchy.org) theme's lighting colour. It updates on every theme switch, and
again after boot, because the fan forgets its colour at power-off.

It works on its own. No MasterHUB or other software is needed. Hub theming is a separate
project, [omarchy-masterhub](https://github.com/phren0logy/omarchy-masterhub).

## The colour

- The fan uses Omarchy's own lighting colour, the same one Omarchy's keyboard-backlight
  scripts use: the theme's `keyboard.rgb` if it has one, else its accent.
- A grey colour becomes the theme's blue.
- The colour is pushed towards full saturation and brightness, because LEDs make pale colours
  look white.
- If the theme defines a border gradient (`hyprland_active_border`, Omarchy's focused-window
  border), the fan spreads it around its 8 LEDs. A grey gradient is ignored.

## Requirements

- Omarchy on a Framework Desktop
- `framework_tool` (`omarchy pkg add framework-system`)

## Install

```sh
git clone https://github.com/phren0logy/omarchy-framework-fan ~/github/omarchy-framework-fan
~/github/omarchy-framework-fan/install.sh            # user part: command and hooks, no root
~/github/omarchy-framework-fan/install.sh --system   # prints the root commands to run yourself
```

**Why there's a root part:** setting the fan needs root. The root part installs two files:
- `omarchy-framework-fan@.service`, a system unit that runs `framework_tool` with 8 colours;
- a polkit rule (polkit is Linux's permission service). It lets **you** start that unit
  without a password, **only** with eight lower-case six-digit colours, and nothing else.

The unit checks the colours again before running anything as root. Every other unit, and every
other action on this one, still needs a password.

**Why the rule checks the user, not the session:** Omarchy starts programs through your systemd
user manager, which polkit counts as neither local nor active.

## Use

```sh
omarchy-framework-fan            # set the fan from the current theme
omarchy-framework-fan --print    # print the 8 colours only
python3 -m unittest discover tests
```

The log is at `~/.local/state/omarchy-framework-fan.log`.

## Uninstall

```sh
rm ~/.local/bin/omarchy-framework-fan ~/.config/omarchy/hooks/{theme-set,post-boot}.d/50-framework-fan
sudo rm /etc/systemd/system/omarchy-framework-fan@.service /etc/polkit-1/rules.d/50-omarchy-framework-fan.rules
sudo systemctl daemon-reload
```

## License

MIT
