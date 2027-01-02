# CHANGELOG

## 2027.01.02

### The AUR check warns about lookalike names

- **What Changed:** when you build a little-used AUR package whose name is one letter away from a well-known one (`gogle-chrome`, `parru`, `firefx`), paru and yay
  now show a warning with the name you probably meant. Such names are used to spread malware. It never stops a build.
- **Technical Details:** the rule is CachyOS's `similarName`, with less noise: packages with 10 votes or more are never questioned, and Arch's own packages
  only count from 7 letters. Measured on 12,000 little-used AUR packages: 1% gets the warning, against 2.4% with the plain rule. The well-known names are the
  AUR packages with 50 votes or more (a list in this package, 1729 names) and everything in core and extra. Refresh the list with
  `tools/update-aur-popular-names.py`. The check takes under a second.
- **Files Modified:** `usr/local/bin/kiro-aur-check`, `usr/share/kiro/aur-popular-names` (new), `tools/update-aur-popular-names.py` (new),
  `usr/share/man/man8/kiro-aur-check.8`, `po/` (line numbers only)

### HP, GPS and LSHW: right icon, and only where the program is installed

- **What Changed:** HP Device Manager, HP Scan, xgps, xgpsspeed and LSHW follow the icon theme. Version 27.01-04 of this morning also showed the HP and GPS
  entries on computers without those programs, in menus that ignore `TryExec` (DankMaterialShell); LSHW had that since November. They are gone there now.
- **Technical Details:** no launchers of our own any more. `kiro-launcher-icons.hook` changes the fixed picture path into an icon name in the program's own
  launcher, after every install or update of it.
- **Files Modified:** `etc/pacman.d/hooks/kiro-launcher-icons.hook` (new), `usr/local/share/applications/gtk-lshw.desktop` (removed), and the four launchers
  of this morning (removed)

## 2027.01.01

### Kiro Lean comes with this package

- **What Changed:** everybody who has Kiro or KiroTux gets Kiro Lean with a normal update. It makes an installed system lean: free 5.0 GB with one click, or choose
  which apps go, and put everything back later.
- **Technical Details:** `kiro-lean` is a new dependency in the package recipe, next to `virtual-machine-tweak-tool`.
- **Files Modified:** the recipe only (`KIRO-PKG-BUILD-APPS`)

### Two keyboard layouts: the switch key keeps working after the next login

- **What Changed:** on X11 desktops the key that switches between two keyboard layouts was gone after logging in again, whichever app or installer had
  saved it. It stays now. Ctrl+Alt+Backspace still ends the session.
- **Technical Details:** `99-killX.conf` is now `00-a-killX.conf`. X uses the last `XkbOptions` it reads, so `terminate:ctrl_alt_bksp` in the old file
  replaced the options that localectl writes to `00-keyboard.conf`. The new name sorts before that file. Tested with a virtual hardware keyboard on
  picard (Ohmychadwm), with a new login each time: two layouts switch, and one layout keeps Ctrl+Alt+Backspace.
- **Files Modified:** `etc/X11/xorg.conf.d/00-a-killX.conf` (renamed), `usr/local/bin/kiro-verify`

## 2026.12.31

### `kiro-audit` explains what it checks

- **What Changed:** every part now starts with one plain sentence about what it checks, in your own language. The end is clear too: "your system is healthy, there is nothing to do", or how many
  problems `kiro-audit --fix` can repair. A video review showed that users could not tell what THP, cgroup delegation and OOMD were, and read an unencrypted disk as encrypted.
- The menu entry said "Check and repair", but it only checks. It now says so, and the audit itself starts with "This only checks your system, nothing is changed".
- Clearer results: "Disk encryption: not used", and the hosts file line says that blocking with hBlock keeps working.
- On a virtual machine the note about failures only appears when there are failures.
- **Technical Details:** `log_section` takes an optional second text; `apply_fix` counts what `--fix` could repair (`FIXABLE`). Findings stay English. 37 texts in 13 languages, the menu entry in 16.
  Tested: a clean run in English and Dutch, `--json`, a failure that can be repaired and one that cannot (files hidden in a private mount), `tests/check.sh` 0 FAIL.
- **Files Modified:** `usr/local/bin/kiro-audit`, `po/*`, `usr/share/applications/kiro-audit.desktop`, the `.mo` files

## 2026.12.30

### `kiro-audit` checks that all fonts are found

- **What Changed:** new part "Fonts": it fails when fontconfig does not know every font folder (icons show as words or boxes), and `--fix` rebuilds the font cache. Before, a system that found 60 of 1114 fonts had 0 failures.
- **Technical Details:** compares the folders with outline fonts in `/usr/share/fonts` with `fc-list`; bitmap fonts don't count, fontconfig may leave them out on purpose. Tested in a VM with the fault recreated:
  1121 fonts PASS, 74 fonts FAIL, PASS again after `--fix`. The heading is translated in 16 languages.
- **Files Modified:** `usr/local/bin/kiro-audit`, `po/*`, the `.mo` files

### `kiro-windows-menu --linux-first` also works after a new installation

- **What Changed:** if you once let Windows start by itself and later installed Kiro again, Windows still started first with systemd-boot. `--linux-first` puts Linux first again now;
  before, it only said so.
- **Technical Details:** systemd-boot keeps that choice in the computer (`LoaderEntryDefault`), not on the disk, while the script only looked for its own note on the disk, which a new
  installation doesn't have. It now reads the stored choice and clears it when it is Windows; a Linux kernel somebody chose there stays. Found and tested on picard.
- **Files Modified:** `usr/local/bin/kiro-windows-menu`

### All fonts are found again after a fresh install

- **What Changed:** a computer installed from Kiro v27.01.03 or KiroTux Ohmychadwm v27.01.02 found 60 of its 1114 fonts, so icons were words or boxes. This update
  repairs it, and new ISOs are right from the start.
- **Technical Details:** new pacman hook `zz-kiro-font-cache.hook`, `fc-cache -rs` after an install or update of this package. An ISO build sets `SOURCE_DATE_EPOCH`;
  fontconfig 2.19 takes that time for every font folder, so the cache made halfway through the installation passes for up to date, also later. Recreated in a VM:
  1116 fonts, 60 with the fault, 60 after an ordinary font install, 1116 after this package. It takes 2.3 seconds.
- **Files Modified:** `etc/pacman.d/hooks/zz-kiro-font-cache.hook`

## 2026.12.29

### `kiro-windows-menu`: the keyboard works on BitLocker's recovery screen

- **What Changed:** with BitLocker on, Windows asks for its recovery key the first time you start it from Kiro's menu. With systemd-boot no key worked on that screen,
  so nobody could type it. Now it does, and this update repairs the menu line that is already there. After the key Windows starts from the menu without a question.
- **Technical Details:** the EFI shell in between was started with `-noconsolein`, and Windows inherits the missing keyboard. `line_present` counts a line with that option as
  missing, so `--auto` writes it again. BitLocker (TPM, PCR 0, 2, 4, 11) accepts one way of starting: after the key from the menu, a start from the computer's own boot
  menu asks again. Tested in QEMU with a real Windows 11 Pro, a virtual TPM and an encrypted Kiro. GRUB and Limine don't use the shell. Tested with BitLocker later:
  both in QEMU, and GRUB on a real computer on 2026-12-30 (picard: asks once, the number keys work, then quiet).
- **Files Modified:** `usr/local/bin/kiro-windows-menu`

### `kiro-windows-menu`: one Windows line with Limine, not two

- **What Changed:** on a KiroTux system with Limine the boot menu could show Windows twice, after an installation and after an update. Both lines worked. Now there is
  one, and a system that already has two goes back to one with this update.
- **Technical Details:** the KiroTux installer makes a Windows entry of its own in `limine.conf`, and `--auto` only knew ours. It takes that entry over now
  (recognised by its `comment:`). An entry somebody made by hand stays, and then ours is not added. Found with a KiroTux test installation in QEMU; tested there:
  double, only the installer's, made by hand, `limine-update`, `--windows-first`, `--linux-first`, `--remove`.
- **Files Modified:** `usr/local/bin/kiro-windows-menu`

## 2026.12.28

### Windows in Kiro's own boot menu

- **What Changed:** new command `kiro-windows-menu`. Kiro and Windows each have their own EFI partition, so neither can break the other, but systemd-boot and Limine
  then don't show Windows, and people think it is gone. Now the menu has a line for it. An update adds it by itself, and `kiro-chroot` puts it back after a repair.
  `--windows-first` lets Windows start by itself, `--linux-first` puts back what it was, `--remove` takes the line out and updates then leave it out.
  In 16 languages besides English.
- **Technical Details:** systemd-boot only starts files on its own partition, so its line starts the EFI shell of `edk2-shell` (new dependency, already on every ISO)
  with a small script that looks for `bootmgfw.efi` and `BCD` on the other partitions. Not with Secure Boot on: that shell is not signed. Limine gets a `guid(...)`
  path; its entry is recognised by its `comment:`, because `limine-update` drops loose `#` lines. GRUB finds Windows with os-prober, so the hook leaves it alone.
  Nothing of Windows is copied or changed: its partition is mounted read-only. The hook never fails an update.
  The first version could hang one: `od` got no file on a computer without the SecureBoot variable (`nullglob`) and waited for the keyboard. Found with kiro-chroot.
  Tested with a real Windows 11 on picard (systemd-boot) and with a pretend one in VMs with systemd-boot, Limine and GRUB.
  Later that day: also for a Windows that shares our EFI partition ("Install alongside"). `--windows-first` said there was no Windows, and Limine didn't show it at all.
- **Files Modified:** `usr/local/bin/kiro-windows-menu` (new), `etc/pacman.d/hooks/kiro-windows-menu.hook` (new), `usr/local/bin/kiro-chroot`, `po/*`,
  `usr/share/locale/*`, `README.md`

### USB Bluetooth sticks no longer stop answering

- **What Changed:** USB Bluetooth adapters stay awake. Some Realtek sticks stopped answering after their first USB sleep, and Bluetooth then failed and
  restarted over and over.
- **Technical Details:** the old `btusb` line in `61-audio-power.rules` did nothing: it wrote `power/*` on the USB interface, which has no such setting. The new
  one runs on `bind` (btusb switches autosuspend on itself when it loads) and sets `../power/control` to `on`. Tested on riker with an RTL8761B stick
  (`0bda:a760`): allowed to sleep, the first command failed 9 of 9 times; awake, no failures, also after a reboot and a reload of the driver.
  Built-in Bluetooth on laptops usually is a USB device too, so it stays awake as well: slightly more battery use.
- **Files Modified:** `etc/udev/rules.d/61-audio-power.rules`, `CHANGELOG.md`

### `kiro-unlock`: no more removing the lock of a running update

- **What Changed:** new command, started by the alias `unlock`. While an update is running it says which program that is and leaves the lock alone;
  a lock that was left behind is removed. In 16 languages besides English (Erik).
  Later that day: it also says how long the update has been running.
- **Technical Details:** pacman, paru and pamac keep `/var/lib/pacman/db.lck` open while they work, so an open file in `/proc/*/fd` is a sure sign, also
  after somebody deleted the file. Tested on a real system during an update whose lock was already deleted.
- **Files Modified:** `usr/local/bin/kiro-unlock` (new), `po/*`, `usr/share/locale/*`, `README.md`

### What Changed
- **`kiro-chroot` puts the NVIDIA driver back in about half the time.** Choice 2 built the driver twice: once with the driver, and once more because the kernels were
  installed again for the start-up files. Now it builds once: 2.5 minutes instead of 5 with one kernel on a test box with an RTX 2060.
- **Choice 1 tells you when NVIDIA's own driver is missing.** It showed only green ticks and pointed to choice 4. The summary now says to run choice 2 if you want
  that driver. Not for cards that are too old for it.
- **It says that building the driver takes several minutes**, so nobody switches the computer off half way. Both new texts are in 13 languages.

### Technical Details
- `renew_start_files`: installing `mkinitcpio` once more runs the start-up file hooks of systemd-boot, GRUB and Limine without the DKMS hook. The kernels only go in
  when a kernel file or the driver is still missing. `check_driver` asks `kiro-hwd detect` and adds advice, no error: the free driver can be a choice.
- Tested on riker (RTX 2060, systemd-boot, btrfs) from the USB stick: driver removed, repair cut off half way, choice 1, choice 2, started from the disk. Limine and
  GRUB: hooks read, not run with an NVIDIA card. In a chroot, systemd-tmpfiles prints "command failed to execute correctly" for `/sys` settings: harmless.

### Files Modified
- `usr/local/bin/kiro-chroot`, `po/`, `usr/share/locale/`

## 2026.12.27

### What Changed
- **New: `kiro-chroot`, also as "Kiro Chroot" in the Kiro Apps menu.** Your Kiro no longer starts? Start from the USB stick and open it. It finds your
  system, asks for the passphrase of an encrypted disk, and lets you choose (Erik): 1 repair it for me (update + kernels + boot loader), 2 put the right NVIDIA driver
  back, 3 put the desktop settings of Kiro back (kiro-skell), 4 take me inside, 5 only mount it on `/mnt`. It shows every command it runs, so you learn the way by hand.
- **You see where you are.** Inside your installed system the terminal has a dark purple background and its own prompt; after `exit` your colours return.
- **Easier to run again.** Something still mounted on `/mnt`? It asks "Shall I unmount it for you?", Enter is enough. Arrow up brings the command back.
  With 4 and 5 it lists the steps, and inside your system arrow up brings the long repair line and `kiro-hwd install`, so you don't type them. Encrypted disks are shown with their size: a swap partition is not needed for a repair, answer `n` there.
- **It runs only from a USB stick.** On an installed system it explains what to do and stops: no password, no search, nothing changed.
- **`kiro-skell` and `kiro-skell-all` make a complete backup.** They replaced files outside `~/.config`, such as `.bashrc`, without a copy. Every file they
  replace is copied first now, and they say where the old settings are. New: `--yes` goes ahead without the question.
- **`kiro-fix-pacman-conf` no longer switches the CachyOS repository on.** The default `pacman.conf` it restores had `[cachyos]` active, while the
  installer leaves it off. It is commented out now, as on a fresh install. ATT's reset button uses the same file.
- **`kiro-chroot` also repairs what a broken download left behind** (Erik). It removes the `download-…` folders in pacman's cache, downloads damaged package lists again,
  and when a downloaded package is damaged it goes on by itself: pacman deletes that file and stops, so the step runs once more.

### Technical Details
- Damaged downloads: the second try only comes when a package left the cache during the first one, so any other error is not tried twice; answer `n` and it stops. A list is
  damaged when `bsdtar` can't read it or it is empty; pacman itself keeps such a list until the server has a newer one. Only `download-??????` folders are removed.
  Tested on a small separate Arch system: each fault made on purpose, questions answered in a real terminal, and a system whose own pacman no longer runs.
- Looks read-only (ext4 `noload`, xfs `norecovery`), btrfs subvolume `@` first; skips partitions in use. LUKS opens as `luks-<UUID>`, the name in the
  installed crypttab and fstab, so `mount -a` inside the chroot finds the rest. Stops when fstab has `/boot/efi` and it did not mount: kernels copied
  by `kernel-install` would go nowhere.
- An emptied EFI partition (found by Erik's own test): choice 1 puts systemd-boot, GRUB or Limine back, with the name and the settings of the installer.
  GRUB's menu is made once more after the kernels, because it lists the ones it finds.
- Also with all of `/boot` emptied, on computers without UEFI (GRUB goes back on the disk), and from a USB stick that started the old way: GRUB then gets
  `--no-nvram`, or it stops half way. The processor updates (`intel-ucode`, `amd-ucode`) go in again when their file is gone.
- Tested in VMs, each one repaired with choice 1 and started again: systemd-boot, Limine (btrfs), GRUB with UEFI, GRUB without UEFI.
- "More help" leads to the wiki page "Repair Kiro from the USB stick", in the language of the messages (the wiki has 14 languages now).
- The menu has a second line under choice 1 that says what else it checks (Erik).
- Choice 1 looks at everything first and asks before each repair (Erik: "all of them sound good"): disk or EFI partition full (pacman cache, kernels
  that are no longer installed), damaged packages after a power cut, old or missing package keys, `/etc/fstab` lines for partitions that are gone,
  login screen switched off, Windows first in the start order. Errors on the disk are only reported: repairing a file system can lose files.
- The damage check compares only packages with a missing or an empty file (15 seconds on a very large system instead of minutes). When a system
  library is damaged and nothing runs in there, `pacstrap` from the USB stick puts it back.
- Tested in VMs: all of them broken at once, an empty `glibc`, and an encrypted system with all of `/boot` emptied: each one repaired and started again.
- Every choice ends with a summary that is checked on the disk (kernel and initramfs over 2 MB, boot loader files, NVIDIA module per kernel); something
  missing gets a red cross and no "Done". Choices 4 and 5 also show the boot loader command when it is needed.
- Choice 3 explains itself and asks first. It runs the `kiro-skell` of the USB stick as the chosen user, on the `/etc/skel` of the installed system: the
  one installed there may be an older one with the smaller backup.
- A repair tool only: no password reset and no way around encryption.
- Tested in VMs on fresh v27.01.01 installs with deleted kernels and damaged initramfs, repaired and started again: BIOS + ext4 + GRUB, UEFI + btrfs +
  systemd-boot, the same encrypted, and encrypted + btrfs + GRUB on UEFI. KiroTux v26.12.24 with Limine too: btrfs, and encrypted ext4.
- Messages translated into the 13 languages the other scripts have.

### Files Modified
- `usr/local/bin/kiro-chroot`, `po/desktop/kiro-chroot.desktop.in`, `usr/share/applications/kiro-chroot.desktop`, `usr/share/man/man8/kiro-chroot.8`, `README.md`, `po/`, `usr/share/locale/`
- `usr/local/share/kiro/pacman.conf`

## 2026.12.25

### What Changed
- **Laptops with a second graphics chip without screen outputs get their desktop back.** X.Org 26.1.0 (Arch, 18 December) crashes on them at the start:
  a black screen, "Failed to read display number from pipe". Many Intel + AMD and Intel + NVIDIA (open driver) laptops have such a chip. A small check
  at every start now switches the extra X screen off on those computers only. The chip still works for games (`DRI_PRIME=1`).

### Technical Details
- `kiro-xorg-headless-gpu.service` runs before the login screen and writes `/etc/X11/xorg.conf.d/05-kiro-headless-gpu.conf` (`AutoAddGPU` off) when one chip
  has outputs and another has none. Not with NVIDIA's own driver: its PRIME offload needs the extra screen. It removes its file when it is not needed.
- Cause: https://gitlab.freedesktop.org/xorg/xserver/-/issues/1967 (reads the first output of a chip that has none). Remove the service once Arch ships
  the repair (merge request 2494).
- Tested on the Yoga (Intel HD 620 + Radeon R5 M330): without it X crashes, with it the desktop starts. Seven other combinations with a made-up `/sys`.

### Files Modified
- `usr/local/bin/kiro-xorg-headless-gpu`, `etc/systemd/system/kiro-xorg-headless-gpu.service`, `etc/systemd/system/multi-user.target.wants/`, `CLAUDE.md`

## 2026.12.24

### What Changed
- **`kiro-audit` checks the Wayland desktop.** On a system with Hyprland, Niri or Wayfire it now looks at the desktop that is running: errors in its
  config, whether the bar and shell (DMS, Noctalia, Impasto, Caelestia, Waybar) are running, whether screen sharing for OBS is installed, and whether
  only one program handles the idle screen-off.
- **`kiro-audit` knows the Surfn Kiro looks on Plasma.** It no longer warns that no Kiro theme is applied when Surfn Kiro Dark or Light is on, and it
  gives one INFO line when Kiro's Plasma settings were left out in the installer.

### Technical Details
- New `check_wayland_desktop()` + `check_wayland_config()`: the edition comes from the compositor's command line or `NIRI_CONFIG`. Hyprland:
  `hyprctl configerrors` (exits 0 with errors too, so the text is read); Niri: `niri validate`; Wayfire has no check of its own, so every name in
  `plugins =` must have its library. Installed but not running gives one INFO line; without a Wayland compositor the section is not shown.
- Tested on KiroTux Hyprland DMS v26.12.24 in a VM: 152/0/0, and a broken config, a stopped DMS and an extra hypridle are each reported.
  Also Niri DMS (150/0/0), Hyprland Noctalia (152/0/0) and Wayfire (157/0/0; a made-up plugin name is reported). Niri Noctalia, Impasto and
  Caelestia: not tested yet.
- Wayfire: `core`, `input`, `input-device`, `output` and `workarounds` are option groups inside Wayfire without a library, so the check skips them
  (our `wayfire.ini` lists `workarounds`, which first gave a false FAIL).

- Plasma: `plasma_value()` reads settings with `~/.config/kdedefaults` first, as the session does; a global theme writes its values there. The theme's
  `defaults` file is now looked up by the active look, because `surfn-kiro-icons-git` ships two. Tested on KiroTux Plasma v26.12.24 in a VM: all nine
  values of both looks match, and without the settings packages 146/0/0.

### Files Modified
- `usr/local/bin/kiro-audit`, `po/` (heading in 15 languages)

## 2026.12.23

### What Changed
- **Low memory no longer closes the whole desktop.** When memory got tight, `systemd-oomd` could end the complete login
  session with every open program. Now the kernel ends the program that uses the most memory, and the desktop, sound and
  D-Bus stay up. Active after the update and a restart.
- **The same protection for the services behind the desktop.** After some updates `systemd-oomd` could still end D-Bus or,
  on Hyprland, the desktop itself. A program that takes too much memory is still stopped.
- **One volume icon, not two.** pasystray, the new volume icon of the Kiro X11 tiling window managers, also starts itself
  in every desktop through XDG autostart. A pacman hook now hides that entry; each tiling WM starts it from its own
  session script.
- **`kiro-audit` checks the new low-memory protection**, both the files and what is really active.
- **`kiro-verify` no longer gives a false warning about huge pages** ("expected 511, got 409"): 409 is the value Kiro sets.
- **New short command `iso`** starts `kiro-iso-version`: it shows which Kiro ISO your system was installed from.

### Technical Details
- On X11 the whole login is one cgroup (`session-N.scope`), so a pressure kill in `user.slice` took all of it. The
  `user.slice` and `session.slice` policies are now `auto`; `system.slice` and the user's `app.slice` keep the 80% rule.
- `user/slice.d/` also matches the user manager's root slice (`-.slice` = `user@.service`), so oomd watched all user services
  as one group: after a `systemctl --user daemon-reload` on Kiro XFCE, from login on KiroTux Hyprland. `-.slice.d` sets it to
  `auto`. Tested in both VMs with a lowered limit: without the file D-Bus or Hyprland is killed and the login ends, with it
  both stay, and a runaway service in `app.slice` is still killed.
- The file is named `zz-kiro-oomd.conf` because older ISOs left an unowned `user.slice.d/oomd.conf` that says `kill`.
- systemd gives user services a kernel kill score of 200, so PipeWire and D-Bus went before the real memory user:
  `OOMScoreAdjust=0` on `user@.service` and `DefaultOOMScoreAdjust=0` make them equal.
- With uwsm the compositor and its apps are one service; `DefaultOOMPolicy=continue` keeps it running when one app is killed.
- Tested in 4 GB VMs with a program that fills memory and swap (Kiro XFCE), and with one forced kill inside the Hyprland
  service (KiroTux Hyprland DMS). Rejected: `ManagedOOMPreference=omit` on the session, oomd then killed small idle services.
- Same pattern as `kiro-picom-autostart-hidden.hook`: `Hidden=true` is added to `/etc/xdg/autostart/pasystray.desktop`
  after each install or upgrade of pasystray or kiro-system-files.
- leftwm runs XDG autostart itself. The packaged entry started pasystray before the default sink existed, so it kept its
  blue "not connected" logo at every login, and our own start was skipped because it already ran.
- `kiro-audit` reads the live policy with `systemctl show user.slice` and `oomctl`, because a later drop-in can win and a
  running user manager keeps the old policy until a restart. Tested on picard (good, and with `kill` forced at runtime)
  and on riker with 26.12-15, where it finds the missing `-.slice.d` file.
- `kiro-verify` still had the kernel default 511; `thp-tuning.conf` sets 409 since 2026-06-26.

### Files Modified
- `etc/systemd/system/user.slice.d/zz-kiro-oomd.conf` (replaces `10-kiro-oomd-per-slice.conf`)
- `etc/systemd/user/session.slice.d/zz-kiro-oomd.conf` (new)
- `etc/systemd/user/-.slice.d/zz-kiro-oomd.conf` (new)
- `etc/systemd/system/user@.service.d/zz-kiro-oom.conf` (new)
- `etc/systemd/user.conf.d/10-kiro-user.conf`
- `etc/systemd/oomd.conf.d/10-kiro-oomd.conf` (comment)
- `etc/pacman.d/hooks/kiro-pasystray-autostart-hidden.hook`
- `usr/local/bin/kiro-audit`, `usr/local/bin/kiro-verify`
- `usr/local/bin/iso` (new symlink to `kiro-iso-version`, like `kes` -> `kiro-enable-ssh`)

## 2026.12.20

### What Changed
- **Virtual machines and containers no longer lose their internet connection after an update.** Kiro set
  `net.ipv4.ip_forward = 0`. libvirt (virt-manager, GNOME Boxes) and Docker set it to 1 when they start, but
  whenever the sysctl files were applied again, Kiro's 0 switched forwarding back off: every NAT VM kept DNS but
  could no longer connect (seen 2026-12-17 on the main dev machine; the KiroTux installer then hung on its internet
  check). The line is gone; Kiro now matches plain Arch and archiso, which set nothing.
- **New short command `kes`** starts `kiro-enable-ssh`: less to type in a VM or on a live ISO.

### Technical Details
- The kernel default is already 0, so the line never changed anything at boot; it only undid a 1 set at runtime.
  Arch's `25-systemd-sysctl.hook` re-applies every sysctl file, ours included, on each systemd, filesystem or
  libvirt upgrade. A comment in its place says why the key is left unset.
- `kiro-verify` reads its expected values from the same file, so its ip_forward check went with the line; the
  now-unused `explain_ip_forward()` helper and its branch in `check_sysctl()` are removed.

### Files Modified
- `etc/sysctl.d/99-kiro-optimizations.conf`
- `usr/local/bin/kiro-verify`
- `usr/local/bin/kes` (new symlink to `kiro-enable-ssh`, like `skell` -> `kiro-skell`)
- `CHANGELOG.md`

## 2026.12.16

### What Changed
- **Kiro's wallpapers now show up in MATE's background picker** (Appearance > Background). It listed only
  MATE's own, years-old wallpapers: MATE finds wallpapers only through an XML list, and Kiro shipped none.

### Technical Details
- New `usr/share/mate-background-properties/kiro.xml` (gnome-wp-list format, the same as celestial-gtk-theme's)
  lists the three images in `/usr/share/backgrounds/kiro/`, option `zoom`. The Kiro Atelier paintings get their own
  list in kiro-atelier-wallpapers, so each package lists only the files it ships.

### Files Modified
- `usr/share/mate-background-properties/kiro.xml` (new)
- `CHANGELOG.md`

## 2026.12.15

### What Changed
- **Every desktop now gets the user folders (Documents, Downloads, Pictures, …) at first login.** On awesome,
  bspwm, chadwm, i3, leftwm, qtile and ohmychadwm a new user got none: these window managers don't run
  `/etc/xdg/autostart/xdg-user-dirs.desktop`, and the systemd unit that xdg-user-dirs enables only starts with
  `graphical-session-pre.target`, which a plain X11 window manager never reaches. Found testing the KiroTux awesome
  ISO (Erik: one fix in kiro-system-files, for every desktop on Kiro and KiroTux).
- **The journal now keeps everything** (Erik, 2026-12-15: "store as much we can"). Kiro stored only warnings and
  kept logs for 3 days, so the kernel's suspend and hibernate lines were never saved: a laptop that hung on resume
  (KiroTux awesome test, Yoga) left nothing to diagnose. Now all levels are stored, with no time limit, up to 1 GB.

### Technical Details
- New symlink `etc/systemd/user/default.target.wants/xdg-user-dirs.service ->
  /usr/lib/systemd/user/xdg-user-dirs.service` (the unit xdg-user-dirs 0.20 ships; there is no
  `xdg-user-dirs-update.service`). `default.target` is reached by every user manager at login, whatever the
  session, so `xdg-user-dirs-update` writes `~/.config/user-dirs.dirs` and creates the folders. On GNOME/KDE it may
  run a second time through `graphical-session-pre.target`; the tool is idempotent.
- Recipe (KIRO-PKG-BUILD-APPS, both kiro-system-files and -nemesis): `xdg-user-dirs` added to `depends`, so the
  symlink never dangles.
- `etc/systemd/journald.conf.d/10-kiro-journal.conf`: `MaxLevelStore=debug` and `MaxLevelSyslog=debug`
  (journald's own default, was `warning`), `MaxLevelKMsg=notice` (only what journald forwards into the kernel ring
  buffer, kept low so it doesn't flood dmesg); `SystemMaxUse=1G`, `SystemMaxFileSize=128M`, `SystemMaxFiles=100`
  (was 100M/50M/10); `MaxRetentionSec=0` and `MaxFileSec=1month` (was 3d/1d). `SystemKeepFree=500M` unchanged, so a
  nearly full disk still drops old entries first.

### Files Modified
- `etc/systemd/journald.conf.d/10-kiro-journal.conf`
- `etc/systemd/user/default.target.wants/xdg-user-dirs.service` (new symlink)
- `CHANGELOG.md`

## 2026.12.14

### What Changed
- **Old installs lose the password left in the saved installer settings (security, Erik: "Y to parts 1 and 2").**
  Calamares saves its settings in `/var/log/Calamares-install.json`, readable by every user, with the user's password
  only "obscured" (reversible in one line); with "same password for the administrator" it is root's password too.
  The Kiro installer has blanked it since 2026-11-09 (`kiro_strip_secrets`), but installs from before that, and every
  KiroTux install until today, still carry it. A new pacman hook blanks those values after every kiro-system-files
  install or upgrade, so existing systems are cleaned at their next update.

### Technical Details
- `usr/local/bin/kiro-strip-install-secrets` (Python, silent, always exit 0: documented exception in CLAUDE.md):
  the same recursive rule as `kiro_strip_secrets` (every non-empty `*password*`/`*passphrase*` string, keys kept),
  written through a temp file + `os.replace`, mode kept; a missing or unreadable file is left alone. Tested on a
  sample record (user, root and LUKS values blanked, hostname/fs kept), a missing file and a non-JSON file.
- `etc/pacman.d/hooks/kiro-strip-install-secrets.hook`: Package trigger on kiro-system-files and the -nemesis twin.
- `tests/check.sh`: `scripts()` lists shell scripts only; `py_scripts()` gets an `ast` parse (py_compile left a
  `__pycache__` in usr/local/bin, which the package would ship).
- Found by the riker test agent on a KiroTux XFCE install (2026-12-14); KiroTux's installer config now strips at
  install time too.

### Files Modified
- `usr/local/bin/kiro-strip-install-secrets` (new), `etc/pacman.d/hooks/kiro-strip-install-secrets.hook` (new)
- `tests/check.sh`, `CLAUDE.md`

## 2026.12.11

### What Changed
- **kiro-audit recognises Limine** (promoted from kiro-system-files-nemesis eac1693). KiroTux installs can choose
  Limine as bootloader; kiro-audit warned "UEFI system but bootloader type unclear" on them. It now passes
  "Limine bootloader is installed". Tested on the twin: kirotux-leftwm QEMU Limine install, 139/1/0 → 140/0/0.
- **kiro-audit no longer fails a KiroTux install where the buyer unticked extras.** The KiroTux installer's new
  "Included extras" page lets a buyer remove groups such as power tuning or the firewall. kiro-audit then reported
  ananicy-cpp missing (2 FAIL), firewalld missing (2 WARN) and the tuned profile missing (1 WARN), so a correct install
  read as broken (kirotux-awesome QEMU install, 2026-12-11: 133/3/2). Those packages now show as INFO "removed in the
  installer (Included extras), not checked". The same install now audits 133/0/0.
- **Bluetooth too** (promoted from kiro-system-files-nemesis ccd3749). KiroTux XFCE can now remove Bluetooth in the
  installer (Blueberry, BlueZ, bluetoothctl). kiro-audit then failed "Bluetooth AutoEnable not set" and warned
  "bluetooth not enabled" (kirotux-xfce QEMU install: 131/1/1). With bluez in the record both show as INFO: 131/0/0.

### Technical Details
- Promotion: the twin's `usr/local/bin/kiro-audit` copied in (the only file that differed besides the twin's docs).
  `check_bootloader()` has a Limine branch after systemd-boot and before GRUB: the `limine` package plus
  `limine.conf` at `/boot/efi`, `/efi` or `/boot`.
- Calamares job `kiro_extras` (kirotux-calamares-config) writes `/etc/kiro-extras-removed`: one package per line,
  `#` group comments, only packages that were actually removed. `extra_removed()` in kiro-audit is true when a package
  is missing **and** listed there; a package reinstalled later is checked as usual again.
- Applies to `check_services` (ananicy-cpp, firewalld) and `check_tuned_profile` (tuned). Without the file (every
  Kiro install, older KiroTux installs) nothing changes.
- Tested on the kirotux-awesome VM with the file absent (133/3/2, unchanged) and present (133/0/0, text and `--json`).
- Bluetooth: `check_kiro_final_config` (AutoEnable in `/etc/bluetooth/main.conf`, a bluez file) and the `bluetooth` entry
  of the `check_services` loop skip when `extra_removed bluez`. Tested on the twin, kirotux-xfce VM: record present
  131/0/0, record moved away FAIL + WARN as before.

### Files Modified
- `usr/local/bin/kiro-audit` (Limine, promoted)
- `usr/local/bin/kiro-audit`, `CHANGELOG.md`

## 2026.12.07

### What Changed
- **Promoted from the testing twin kiro-system-files-nemesis** (Erik, 2026-12-07), after the picard desktop tests:
  - **Every desktop reads "Kiro ..." in the login screen:** MATE, Cinnamon, Cinnamon (Wayland), GNOME, Budgie, Plasma
    and Plasma Bigscreen now read Kiro Mate, Kiro Cinnamon, Kiro Cinnamon Wayland, Kiro Gnome, Kiro Budgie, Kiro
    Plasma and Kiro Plasma Bigscreen, in every language, like the TWMs and XFCE already did.
  - **picom's XDG autostart entry is hidden:** picom-git's `/etc/xdg/autostart/picom.desktop` started picom with no
    config in XFCE, Cinnamon, MATE and leftwm, where it stopped with "Backend not specified" at every login. Every
    Kiro session starts its own compositor.
  - **A user who started plain i3 once now gets Kiro's i3 config:** upstream i3's config wizard leaves an empty
    `~/.config/i3`, and `kiro-seed-config` took that for the user's own config.

### Technical Details
- `kiro-session-names.hook`: Path triggers on the 7 upstream session files plus a Package trigger on
  kiro-system-files(-nemesis); an inline `sh` rewrites `Name=` and every `Name[xx]=`. Session ids stay, so
  `DESKTOP_SESSION`, archlinux-logout, SDDM's remembered session and autologin are untouched. Tested on picard.
- `kiro-picom-autostart-hidden.hook` (picom, picom-git, kiro-system-files(-nemesis); PostTransaction) appends
  `Hidden=true` once; the file belongs to picom-git, so a hook, not a shipped file.
- `kiro-seed-config`: an empty destination folder is `rmdir`ed (empty only, links skipped) before the "nothing there
  yet" check; works for every TWM. picard: olduser's empty `~/.config/i3` seeded, kiro-i3 desktop test GO.
- Files copied unchanged from the twin (they name both packages), so the twin keeps merging production cleanly.

### Files Modified
- `etc/pacman.d/hooks/kiro-session-names.hook` (new)
- `etc/pacman.d/hooks/kiro-picom-autostart-hidden.hook` (new)
- `usr/local/bin/kiro-seed-config`

## 2026.12.05

### What Changed
- **Removed the pamac icon stopgap (`kiro-appstream-jxl2png` + its pacman hook).** pamac 12.0.0 draws the JPEG XL
  appstream icons itself (upstream fix for manjaro/pamac#595), so the icons no longer need converting to PNG.
  Tested on riker with real JXL icons and the hook parked: pamac 11.7.5 showed blank icons, 12.0.0 showed them all.
  Systems that ran the hook keep their converted icons until the next `archlinux-appstream-data` update; pamac 12
  shows both kinds.
- **See-through alacritty by default where the user has no alacritty config** (KiroTux; Erik). New
  `/etc/alacritty/alacritty.toml` with `opacity = 0.8` (the kiro-dot-files value). alacritty reads it only when
  `~/.config/alacritty/alacritty.toml` (and its other user paths) do not exist, so the Kiro ISO (kiro-dot-files
  gives every user a config) is unchanged and a choice in alacritty-tweak-tool always wins.

### Technical Details
- The package upgrade removes `/usr/local/bin/kiro-appstream-jxl2png` and
  `/etc/pacman.d/hooks/kiro-appstream-jxl2png.hook`. `po/make-mo.sh` dropped its one translated message from the
  catalogs. `tests/check.sh`: 0 FAIL, 0 WARN.
- alacritty 0.17 config search order ends with `/etc/alacritty/alacritty.toml` (man alacritty). Replaces the
  `alacritty -o window.opacity=0.85` tried the same day in the bspwm/hlwm/awesome/river twins: a command-line
  option beats every config file. Nothing else owns `/etc/alacritty`.

### Files Modified
- `usr/local/bin/kiro-appstream-jxl2png` (deleted), `etc/pacman.d/hooks/kiro-appstream-jxl2png.hook` (deleted)
- `README.md`, `po/*.po`, `po/kiro-system-files.pot`, `usr/share/locale/*/LC_MESSAGES/kiro-system-files.mo`
- `CHANGELOG.md`
- `etc/alacritty/alacritty.toml` (new)

## 2026.12.03

### What Changed
- **New `kiro-seed-config`: one helper that gives a user a desktop's config when it is missing.** `/etc/skel` only
  reaches users created after a desktop was installed; a second user, a desktop added with plain pacman or a deleted
  folder left the session without its config (Hyprland editions don't start at all, bspwm and river have no keys).
  The tiling window managers' session launchers will call this helper before they start; nothing calls it yet in
  the released packages, so this changes nothing for users today. The `-nemesis` test packages call it first.

### Technical Details
- `usr/local/bin/kiro-seed-config <path-under-skel> ...`: per path, copy `/etc/skel/<path>` to `$HOME/<path>`
  only when that does not exist and is not a link (`cp -r` to `.kiro-new`, then `mv`; the temp copy is removed on
  failure). Leading `/` stripped, paths with `..` refused. Plain `sh`, silent, always exit 0, no `kiro-common.sh`
  (runs inside a login; documented exception in CLAUDE.md and Kiro-HQ `TEMPLATE_EXCLUSIONS.md`).
- Tested on the main dev machine against a scratch skel: copy of folders and files, existing folder and dangling link
  untouched, read-only `~/.config` (exit 0, nothing left), space in `$HOME`, no arguments. `tests/check.sh`: 0 FAIL,
  0 WARN; shellcheck clean.

### Files Modified
- `usr/local/bin/kiro-seed-config` (new)
- `CLAUDE.md`, `CHANGELOG.md`

## 2026.11.30

### What Changed
- **kiro-audit: the tumbler check no longer FAILs on systems without tumbler.** It failed whenever `libgepub` was
  missing, but only tumbler (Xfce's thumbnailer) needs it. A Plasma-only install has neither, so every Kiro Plasma
  install got a false FAIL. Found on the v26.11.30 Plasma ISO test on riker: 181 / 6 / 1 before, 181 / 6 / 0 after.

### Technical Details
- `check_tumbler` returns early with an INFO line when `pkg_missing tumbler`. On systems with tumbler the PASS/FAIL
  is unchanged. The INFO text stays English like the other findings, so there are no new catalog strings.

### Files Modified
- `usr/local/bin/kiro-audit`

## 2026.11.26

### What Changed
- **AUR check before paru builds a package (on by default).** paru now shows the lines of an AUR package worth a
  look before it builds it: download-and-run, reading `~/.ssh` or browser data, unverified sources, services
  enabled from an install script, and the package's AUR history (orphaned, maintainer changed, less than 30 days
  old, very few votes). On a dangerous finding it asks `Continue building <pkg> anyway? [y/N]`; no (or no terminal)
  stops the build. Warnings and notes are only shown. It is a reading aid, not a guarantee, and says so.
- New `kiro-aur-check` (what paru runs) and `kiro-paru-aur-check` (switches it on/off in `/etc/paru.conf`), with
  man pages. A pacman hook adds the check once when paru or kiro-system-files is installed or updated; a user who
  switched it off, or runs a `PreBuildCommand` of their own, is left alone.
- **The same check for yay.** yay 13 and newer runs it too, before its menus, downloads and builds, for every AUR
  package including AUR dependencies; on Danger + no it stops with "build stopped by the AUR check". New
  `kiro-yay-aur-check` switches it on/off in the user's `~/.config/yay/init.lua` (man page included).
- **On an update, the changes since the installed version.** Before paru or yay builds an update, the check now
  shows what changed in the package's files since the version you have, at most 200 lines. Malware often arrives
  as an update to a package people already trust; this is the part to read. Same method as CachyOS's Package
  Installer, which shows this diff in its GUI.
- **Findings in colour:** `[DANGER]` bold red, `[WARNING]` orange (yellow on terminals without 256 colours),
  `[INFO]` blue — for the scanner's findings and the AUR history lines, with paru and with yay.
- **Told in the terminal when the check is off.** When paru or yay is installed or updated, pacman now ends with a
  few coloured lines: Kiro has an AUR check, it is off for you, switching it on is up to you — through ATT (Pacman
  page, AUR check) or one command per helper. **Once per user, never a nag:** after it has been shown it stays
  quiet, and someone who switched the check off themselves never sees it. It appears when this package first
  brings it, or later when paru or yay is first installed. New `kiro-aur-check-notice` (man page included); it
  never changes a config.

### Technical Details
- The scanning is CachyOS Package Installer's `cachyos-pi-scan` (new nemesis package from KIRO-PKG-BUILD-3PARTY,
  a dependency of this package). Without it the check prints one line and the build goes on — it never blocks
  because of us.
- **Why before the build, not a pacman hook:** makepkg runs the PKGBUILD as the user before pacman is called; a
  pacman hook would come too late. paru's `PreBuildCommand` runs in the PKGBUILD's folder with `PKGBASE` set.
  **It belongs in `[bin]`, not `[options]`** (paru-git 2.2.1 rejects it there as unknown). A non-zero exit makes
  paru stop with "failed to run" before the build (proven on picard with a probe package).
- paru reads one config: `/etc/paru.conf` (owned by paru, a backup file) unless the user has
  `~/.config/paru/paru.conf`. `kiro-paru-aur-check` therefore edits `/etc/paru.conf` in place: under an existing
  `[bin]`, or a new `[bin]` at the end (stock paru.conf only has a commented `#[bin]`), with a `# Kiro: AUR check`
  marker. `--disable` comments the line and keeps the marker, so the hook's default run (no option) leaves it off.
  `--status` prints on / off / other / no-paru for ATT. `KIRO_PARU_CONF` / `KIRO_PI_SCAN` point both scripts at
  scratch files for tests.
- **Every Kiro user has their own `~/.config/paru/paru.conf`** (kiro-dot-files skel, with `SkipReview` on), so
  paru never reads `/etc/paru.conf` for them — found on picard when paru built a test package without the check.
  New installs get the line from the skel (kiro-dot-files, same day). Existing users: `kiro-paru-aur-check --file
  ~/.config/paru/paru.conf --enable` (what the ATT switch runs). The hook does **not** rewrite home folders.
  Writes keep the file's owner and mode (root rewriting a user's file leaves it `user:user 644`, checked on
  picard); the root check became "can I write this file and its folder".
- The hook triggers by **path** (`etc/paru.conf`, the script itself), not by package: ATT's Repair skips every
  target of a `kiro-*` hook, and a package target would hide all of paru's files from it.
- AUR history comes from the AUR RPC v5 (`curl --max-time 5`), same thresholds as CachyOS's `scanMetadata`; no
  answer → one "skipped" line. Translations: headings and prompts in 13 languages (report-tool rule), findings
  stay English.
- Tested: paru.conf logic on scratch copies (stock, existing `[bin]`, own PreBuildCommand, off stays off, no
  duplicates); `kiro-aur-check` on fixtures and on AUR `yay-bin` (0.3 s); real paru on picard with clean / warning /
  danger PKGBUILDs — warning builds, danger + n stops before the build, danger + y builds; `tests/check.sh` 0 FAIL.
  Then with the real `cachyos-pi-scan` 2.0.1-1 package on picard: findings and AUR history correct. Fix: with no
  terminal to ask, the "stopped" banner showed twice — it now stops right after the first one.
- **yay:** yay 13+ has a Lua config (`~/.config/yay/init.lua`) with an `AURPreInstall` autocmd: once per AUR package
  base (dependencies included), after the PKGBUILDs are fetched, before the clean/diff/edit menus, `makepkg
  --verifysource` and the build; `yay.abort()` stops it without a traceback (yay `959f0d5`, `doc/lua.md`,
  `pkg/sync/workdir/aur_preinstall.go`). `/usr/share/kiro/yay/aur-check.lua` registers it and runs `PKGBASE=<base>
  kiro-aur-check '<dir>'` through `os.execute` (terminal inherited, so y/N works); a non-zero exit → `yay.abort`.
  It accepts both shapes of `os.execute`'s result (number in gopher-lua / Lua 5.1, boolean in 5.2+), tested with a
  stub in lua5.1 and lua 5.4, with quotes in the package name and folder.
- yay has **no system-wide config**, so `kiro-yay-aur-check` edits the user's own file: one marked line that loads
  the hook only when it exists (`if io.open(...) then dofile(...) end`), so yay still starts if kiro-system-files
  is removed. `--enable` creates `~/.config/yay/init.lua` (and the folder) owned like the folder above it, mode
  644; `--disable` comments the line out; `--status` prints on / off / no-file and is the default. The rest of a
  user's init.lua is kept. No pacman hook: root never edits home folders (skel for new accounts, ATT for existing).
- Update diff (`update_diff`, CachyOS `aurclient.cpp` findCommit/diffSince): in the AUR git clone paru and yay build
  in, take the first installed `pkgname` of `.SRCINFO`, walk `git rev-list --max-count=200 HEAD -- .SRCINFO`, and use
  the **oldest** commit whose pkgbase version (`[epoch:]pkgver-pkgrel`) `vercmp`s equal to the installed one (a
  maintainer can reuse an old version later). Then `git diff <it> HEAD -- . ':(exclude).SRCINFO'`. git runs as
  CachyOS runs it: `core.hooksPath=/dev/null`, no system/global config, `--no-ext-diff --no-textconv`, and
  `--attr-source=<empty tree>` so a package's `.gitattributes` cannot mark its PKGBUILD binary and hide the change
  (tested: plain git said "Binary files differ", the check showed the line). Not a git clone, not installed (a new
  install) → nothing; version not in the history (-git packages) → one line; over 200 lines → the rest as a
  `git -C … diff` command. 4 new strings in 13 languages. Tested on an AUR clone of pfetch with installed versions
  1.10.0-1 (diff), 1.11.0-1 (unchanged), 9.9-1 (not in history), the limit, and German.
- Colours: `colorize()` (awk) colours only the level tag at the start of a line. The scanner's output is captured
  first (`findings="$(…)" || status=$?`) so its exit status survives — a pipe would hand the ERR trap a non-zero
  pipeline. Orange is `tput setaf 208` when `tput colors` ≥ 256. Colour variables come from `kiro-common.sh`, empty
  when stdout is not a terminal, so logs and pasted reports stay plain (checked).
- Notice hook `zz-kiro-aur-check-notice.hook`: `Type = Path` on `usr/bin/paru` / `usr/bin/yay` (Install, Upgrade —
  catches paru, paru-bin, paru-git, yay-bin …) plus `Operation = Install` on the notice script itself, which fires
  only when the file is new, so a later kiro-system-files update stays quiet. **Not named `kiro-*`:** ATT's Repair
  skips every target of a `kiro-*`/`edu-*` hook because those rewrite their targets; this one only reads, so paru's
  and yay's binaries stay checked. `zz-` sorts it after `kiro-paru-aur-check.hook`, so it sees the state that hook
  leaves. The user is `SUDO_USER` (paru and yay call `sudo pacman`); their own `~/.config/paru/paru.conf` wins over
  `/etc/paru.conf` as paru does, and the paru command shown needs `sudo` only for `/etc/paru.conf`. pacman pipes
  hook output, so `kiro-common.sh` leaves the colours empty; the script takes them from `TERM` (`tput -T`) unless
  `NO_COLOR` or a dumb terminal. Once only: a per-user stamp in `/var/lib/kiro/aur-check-notice/` (the hook runs
  as root) is written after the notice; "switched off by the user" = Kiro marker present with the line commented
  (paru: `# Kiro: AUR check`, yay: `-- Kiro: AUR check`) or an own `PreBuildCommand`. Tested: 1st run shows, 2nd
  run silent, both helpers switched off by the user silent. Earlier tests on scratch configs: off/off, on/on (prints nothing), no user, piped with
  `TERM=xterm-256color` (colour codes present), Dutch and Japanese; `tests/check.sh` 0 FAIL. 5 new strings in the
  13 languages, ATT's own words for the page and section name.

### Files Modified
- `usr/local/bin/kiro-aur-check`, `usr/local/bin/kiro-paru-aur-check`, `etc/pacman.d/hooks/kiro-paru-aur-check.hook`,
  `usr/share/man/man8/kiro-aur-check.8`, `usr/share/man/man8/kiro-paru-aur-check.8` (new); `po/*`, `usr/share/locale/*`
- `usr/local/bin/kiro-yay-aur-check`, `usr/share/kiro/yay/aur-check.lua`, `usr/share/man/man8/kiro-yay-aur-check.8`
  (new); `usr/local/bin/kiro-aur-check`, `usr/share/man/man8/kiro-aur-check.8` (mention yay)
- `usr/local/bin/kiro-aur-check-notice`, `etc/pacman.d/hooks/zz-kiro-aur-check-notice.hook`,
  `usr/share/man/man8/kiro-aur-check-notice.8` (new); `po/*`, `usr/share/locale/*`

## 2026.11.24

### What Changed
- **`NVreg_DynamicPowerManagement=0x02` is back in `nvidia.conf` for every NVIDIA machine** (reverts this
  morning's 26.11-16 change). The plan was to set it only on Turing laptops, through kiro-hwd, as CachyOS chwd
  `2305306` does. But the riker upgrade test showed kiro-hwd doesn't run on every install path: the NVIDIA boot entry
  (`driver=nonfree`) skips the kiro-hwd job, and older installs may not have kiro-hwd at all (this package doesn't
  depend on it). A Turing laptop on those paths would lose 0x02 and keep its GPU powered at idle. 0x02 on a desktop
  or a non-Turing card is harmless, which is how Kiro shipped it until today.

### Technical Details
- Both files are restored byte for byte from before `5217aef`. kiro-hwd 26.11-04 still writes
  `10-kiro-hwd-nvidia.conf` on Turing laptops it handles; that file sets the same value, so the two don't clash.
- On the NVIDIA-entry install nvidia loads from the root filesystem (not the initramfs), so the line applies after
  a plain reboot; on a kiro-hwd (line 3) install it reaches the initramfs at the next rebuild, the same as before.

### Files Modified
- `etc/modprobe.d/nvidia.conf`
- `etc/udev/rules.d/64-gpu-optimization.rules`
- `CHANGELOG.md`

## 2026.11.20

### What Changed
- **New default Kiro wallpaper.** `kiro-wallpaper.jpg` is now a Kiro Atelier painting: diagonal blue palette-knife
  strokes over dark grey, 3840x2160. Every Kiro desktop already points to this path, so the new wallpaper shows up on
  all of them without touching another package.

### Technical Details
- Same file name, file swapped in place (`blue-and-black-background-with-a-pattern-of-hexagons-palette-knife-0.75`
  from the KA pack pool). JPG, 434 KB (the old one was 450 KB).

### Files Modified
- `usr/share/backgrounds/kiro/kiro-wallpaper.jpg`

## 2026.11.19

### What Changed
- **Web pages and links open in Firefox by default.** With no default browser set, DankMaterialShell's `dms-open`
  won (it sorts first among the apps that claim web pages), and outside a DMS session it only replies "DMS is not
  running": Kiro News and every other link opened nothing. Seen on picard, where a DMS edition is installed next to
  noctalia. A browser the user picks, or a desktop's own default list, still wins.

### Technical Details
- `usr/share/applications/mimeapps.list` (the lowest-priority default list) gains `text/html`,
  `application/xhtml+xml`, `x-scheme-handler/http` and `x-scheme-handler/https` = `firefox.desktop`. Firefox is on
  the Kiro and KiroTux ISOs; without it xdg-mime skips the entry and falls back as before.

### Files Modified
- `usr/share/applications/mimeapps.list`

## 2026.11.15

### What Changed
- **The whole systemd-oomd policy now lives in this package.** The kiro-iso airootfs carried its own
  `system.slice.d/oomd.conf`, `user.slice.d/oomd.conf` and `/etc/systemd/oomd.conf`, which landed on every install
  unowned and overlapped with this package's drop-ins. The one that mattered, the `user.slice` policy, moves here;
  the ISO copies are removed in kiro-iso and kiro-iso-next the same day. Found by a kiro-check on the Medion.

### Technical Details
- New `etc/systemd/system/user.slice.d/10-kiro-oomd-per-slice.conf` with `ManagedOOMMemoryPressure=kill` and no
  limit of its own, so `/user.slice` keeps the default 60% exactly as before (`oomctl` on the Medion: system.slice
  80%, user.slice 60%, app.slice 80%). It is not a duplicate of `user/slice.d/`: that one applies inside each
  `systemd --user` instance, this one to the system manager's `user.slice`.
- The ISO's `oomd.conf` only set the systemd default limit (60%) and the 20s duration this package already sets in
  `oomd.conf.d/10-kiro-oomd.conf`, so dropping it changes nothing.

### Files Modified
- etc/systemd/system/user.slice.d/10-kiro-oomd-per-slice.conf (new)
- etc/systemd/oomd.conf.d/10-kiro-oomd.conf (comment lists the three per-slice files)
- CHANGELOG.md

## 2026.11.14

### What Changed
- **pamac shows app icons again.** Since `archlinux-appstream-data` 20260910 every app icon is a JPEG XL file, and
  the GTK 4.24 call pamac uses to draw them draws nothing for JPEG XL, so all icons in pamac were blank. The new
  pacman hook `kiro-appstream-jxl2png.hook` rewrites the icons as PNG data after every install or upgrade of
  `archlinux-appstream-data` (and of this package, so existing installs are fixed on update).
- New script `kiro-appstream-jxl2png` does the conversion; two new messages translated into all 16 languages.

### Technical Details
- GTK reads the image content, not the file extension, so the icons keep their `.jxl` names and pamac's paths keep
  working. Conversion with `djxl` (libjxl, which glycin and so gtk4/pamac already depend on), in parallel with
  `xargs -P nproc`; files that already start with the PNG signature are skipped, so a rerun is a ~2.5 s no-op.
- Failed files are left as they were; a warning with the count is printed. `pacman -Qkk archlinux-appstream-data`
  reports the converted icons as altered, which is expected.
- Tested on picard (Kiro, `pamac-aur` 11.7.5, gtk4 4.24.1): blank icons before, all icons shown after; the hook
  fired on a reinstall of `archlinux-appstream-data` and converted all 3,863 icons.
- Fix the same day: the script was committed without its exec bit (644), so the hook failed with "call to execv
  failed (Permission denied)". Now 755 in git.
- Temporary: remove once pamac loads its icons through GdkTexture/gdk-pixbuf (upstream issue in preparation).

### Files Modified
- usr/local/bin/kiro-appstream-jxl2png (new), etc/pacman.d/hooks/kiro-appstream-jxl2png.hook (new)
- po/*.po, po/kiro-system-files.pot, usr/share/locale/*/LC_MESSAGES/kiro-system-files.mo
- README.md, CHANGELOG.md

## 2026.11.09

### What Changed
- **systemd-resolved no longer answers LLMNR (Link-Local Multicast Name Resolution).** It was on by default, so
  any machine on the local network could query, and spoof answers for, this computer's name. DNS plus avahi's mDNS
  cover local names.
- **The system ignores ICMP redirects.** Before, it accepted them (IPv6 everywhere, IPv4 on new interfaces and
  "secure" ones from the gateway), so a machine on the LAN could re-route this computer's traffic through itself.
- kiro-audit checks for `LLMNR=no` in the systemd-resolved configuration and warns when it is missing.
- kiro-audit's sysctl security baseline also checks that ICMP redirects are ignored.

### Technical Details
- `LLMNR=no` added to the existing `etc/systemd/resolved.conf.d/10-kiro-mdns.conf` drop-in, next to
  `MulticastDNS=no` and `ReadEtcHosts=no`; the file keeps its name so upgrades replace it in place.
- `check_resolved_config()` in kiro-audit gets a third check in the same grep-the-drop-ins style. The finding text
  stays English, like the other report findings.
- `99-kiro-optimizations.conf`: `accept_redirects = 0` for `net.ipv4.conf.{all,default}` and
  `net.ipv6.conf.{all,default}`, plus `secure_redirects = 0` for IPv4, next to the existing `send_redirects = 0`.
  These are core netns sysctls, present on every kernel; IPv6 router advertisements are unaffected.
- `check_sysctl_security()` gets the same six keys in its `expected_values` table. `default` is checked as well as
  `all`: with forwarding off, IPv4 accepts redirects on an interface when either its own value or `all` is on,
  and new interfaces inherit `default`.

### Files Modified
- etc/sysctl.d/99-kiro-optimizations.conf
- etc/systemd/resolved.conf.d/10-kiro-mdns.conf
- usr/local/bin/kiro-audit
- CHANGELOG.md

## 2026.11.07

### What Changed
- **LSHW (HardWare LiSter) has an icon in the menu again.** Its launcher points at a fixed file path that XFCE's
  menu showed as an empty spot, and that no icon theme can replace. Kiro's copy of the launcher uses the `hwinfo`
  icon, which both Kiro icon themes (neo-candy-icons and Surfn Kiro) have.

### Technical Details
- New `usr/local/share/applications/gtk-lshw.desktop`: lshw's own launcher with `Icon=/usr/share/lshw/artwork/logo.svg`
  changed to `Icon=hwinfo`, plus a comment explaining why. `/usr/local/share` comes before `/usr/share` in
  `XDG_DATA_DIRS`, the same way the timeshift-gtk, firewall-config and nm-connection-editor overrides work.
  Everything else stays lshw's (B.02.20); `desktop-file-validate` only warns about lshw's own deprecated
  `Application` category and `Encoding` key.

### Files Modified
- usr/local/share/applications/gtk-lshw.desktop (new)

## 2026.11.03

### What Changed
- **The login screen and system services follow the install language.** `10-kiro-system.conf` no longer
  forces `LANG=en_US.UTF-8` on every system service. That line kept SDDM, and so the login screen, in English on
  every non-English install.
- **The 7 menu entries speak the user's language.** Kiro Website, Kiro Releases, Kiro Discussions, Kiro Source Code,
  System Information, Kiro System Audit and Hardware Probe Report now carry a translated Name and search Keywords
  in all 13 Kiro languages (de, es, fr, hu, it, ja, nl, pl, pt_BR, ro, ru, tr, zh_CN). Before, only the small
  GenericName/Comment line was translated and the menu name stayed English. Hungarian and Romanian are new;
  Portuguese, Ukrainian and Czech, which the entries already had, are kept.
- The menu entries are now generated from gettext catalogs, like the other translated Kiro apps.
- **The 26 `kiro-*` scripts speak the user's language too** (ROADMAP §4 #16b, for the 1 Jan ISO). The fixers
  (kiro-skell, kiro-skell-all, kiro-xlibre-swap, kiro-fix-*, kiro-get-*, kiro-set-cores*, kiro-enable-ssh,
  kiro-which-vga, …) and the shared messages of `kiro-common.sh` are translated in full. The report tools
  (kiro-audit, kiro-verify, kiro-report, kiro-calamares-log, kiro-diag, kiro-lint, kiro-probe-report) translate
  their headings and prompts only: users paste their findings into Discussions, so the findings stay English.
- When a script asks for root through the polkit dialog (pkexec), the root run now keeps the user's language.
- kiro-audit: the header labels (Host, Kernel, Date, Virt), the closing "Audit completed with …" lines, the
  virtual-machine notice and "Checking groups for user" are translated too (found on a test VM: they were plain
  `echo` lines the first round missed). The PASS/WARN/FAIL findings and counters stay English. The labels are
  padded by character count, so they line up in every language.
- **New `tests/check.sh`**, run by `up.sh` before every push: a FAIL blocks the push. `--installed` checks the
  built package after the flow.
- **kiro-audit no longer warns about a missing NVIDIA driver on `driver=free` installs.** With an NVIDIA card and
  nouveau driving it, the audit warned "nvidia-open-dkms not installed" and "nvidia-utils not installed" (seen on
  two test laptops). It now passes with "nouveau in use (driver=free)". Pascal/Maxwell installs that got
  `nvidia-580xx` from kiro-hwd no longer get that warning either.
- **The password dialog is fully Dutch on a Dutch install.** polkit-gnome, the agent that draws it, never had a
  Dutch translation (upstream archived at 0.105; the other 12 Kiro languages are covered), so the dialog mixed a
  Dutch heading with English body text, "Password:" and "Authenticate". Kiro now ships the missing catalog.

### Technical Details
- `po/polkit-gnome/nl.po` (46 strings, informal "je", "rootgebruiker" as in polkit's own Dutch heading); same
  msgids as upstream (`msgcmp` against the German catalog). `po/make-mo.sh` compiles it to
  `usr/share/locale/nl/LC_MESSAGES/polkit-gnome-1.mo` with `msgfmt --check`, no msgmerge since the strings are
  frozen. polkit-gnome doesn't own that path, so no file conflict. Checked on a test VM (nl_BE): heading, body,
  Wachtwoord, Annuleren and Authenticeren all Dutch. The `.po` line-number references were refreshed by the same run.
- Removed `DefaultEnvironment="LANG=en_US.UTF-8"` and its Environment header from
  `etc/systemd/system.conf.d/10-kiro-system.conf` (there since the first commit, no stated reason). systemd now
  takes LANG from `/etc/locale.conf`, the Arch default. Tested on a Kiro VM with a Dutch system: with the line
  systemd, the sddm daemon and the greeter ran `en_US`; without it (`daemon-reexec` + sddm restart) all three ran
  `nl_BE` and the login screen turned Dutch. No failed units. Service messages in the journal can now be in the
  install language.
- Scripts use the ohmychadwm-menu pattern: `_t "Text"` (gettext) and `_tf 'Text with $var'` (eval_gettext, so a
  translator can move the value), English when gettext is missing. Domain `kiro-system-files`, the same one as the
  menu entries; `po/make-mo.sh` now extracts the shell strings as well (xgettext Desktop + Shell, joined with
  msgcat) and also compiles `usr/share/locale/<lang>/LC_MESSAGES/kiro-system-files.mo`. No PKGBUILD change: the
  package copies `usr/` as is.
- The init block lives in `kiro-common.sh`; kiro-skell, kiro-skell-all, kiro-audit and kiro-calamares-log are
  self-contained and carry their own copy. Off-Kiro (ATT's `skell` copy) there is no catalog, so it stays English.
- Sibling fallback: without `LANGUAGE`, a pt_PT system gets `LANGUAGE=pt_PT:pt_BR` and zh_TW / zh_HK gets
  `zh_TW:zh_CN` (glibc never falls back across countries by itself). The user's locale stays first, so pacman and
  other programs keep their own pt_PT / zh_TW text; glibc falls through the list per message.
- kiro-report drops kiro-diag's closing "done" line by its translated text (it matched the English before), and
  `kiro-set-cores`, a bare script name, is no longer sent through gettext.
- pkexec scrubs the environment; `ensure_root` (kiro-common.sh) and kiro-audit's own copy now pass LANG,
  LANGUAGE, LC_ALL and LC_MESSAGES through `pkexec env`, next to TERM and PATH.
- Answer keys (`y/n`, `Y/y`, `[1/2/3]`, the menu numbers) stay literal, with a `Translators:` comment. `--help`
  text stays English (heredocs). Machine-read output stays English (nothing parses kiro-* stdout; ATT's
  `keep_kirotux_repo` discards it).
- `log_*` functions are unchanged; their arguments are wrapped at the call site. Plain messages were wrapped with a
  converter (only literal text plus simple `$var`), the rest by hand: multi-line xlibre-swap texts, array values
  kept after a translated label, messages printed before `kiro-common.sh` is sourced left untranslated.
- `# shellcheck disable=SC2034` marks the locals that are only read inside a `_tf` string.
- 312 script strings per language. 15 were reused from the other Kiro catalogs (exact matches only); the rest were
  drafted by 5 Claude Sonnet agents with the register rules, then imported behind guards (same `$var` names, line
  breaks, leading/trailing spaces, answer keys). Second review by 5 fresh reviewers: 153 fixes taken (zh_CN
  full-width punctuation 88, ro 19 (one Romanian word for backup, the ATT one), de 11, fr/tr/pl 7, ru 4, it 3, nl/pt_BR/hu 2,
  ja 1, es 0). The 4 link-entry URLs stay untranslated. cs, pt and uk keep only the menu entries; pt_PT reads
  pt_BR for the scripts.
- `tests/check.sh` (~8 s, 25 checks): `bash -n`; no new shellcheck warnings against `@{upstream}`; every script
  calling `_t`/`_tf` defines it or sources the library first, the 4 self-contained scripts keep their init, no bare
  script name in the catalog; the `.pot` matches a fresh extraction, every `.po` passes `msgfmt --check` and
  compiles byte-identical to its shipped `.mo`; untranslated strings in the 13 languages are a WARN, not a FAIL;
  dry runs from temp copies wired to the repo's library and catalogs (kiro-skell, kiro-skell-all, kiro-fix-mirrors,
  kiro-calamares-log in de and ja, kiro-skell in C and with gettext removed from PATH), no unfilled `$var`, the
  pt_PT/zh_TW fallback, and the language through both pkexec re-execs. Tested by breaking a repo copy four ways
  (new string without make-mo.sh, broken `$var` in de.po, init block removed, .po edited without the .mo): each
  gave one FAIL naming the fix. `--installed` compares the installed library, kiro-skell, kiro-audit and German
  catalog with the repo and runs the installed kiro-skell in German.
- `up.sh` gains `run_checks` before the commit, so it now differs from the canonical HQ copy (sync-boilerplate
  sees it as CUSTOM and skips it, as with ohmychadwm).
- Gates: `msgfmt --check`, pofilter (xmltags, printf, urls, spacing, newlines) clean in all 13; dry runs of
  kiro-skell checked in de, ja, nl, ro, tr and zh_CN, plus kiro-xlibre-swap `--status` and kiro-lint in Dutch.

### Technical Details (menu entries)
- English sources live in `po/desktop/*.desktop.in`; `po/make-mo.sh` extracts them into `po/kiro-system-files.pot`,
  merges each `po/<lang>.po`, checks it with `msgfmt --check` and writes `usr/share/applications/` with
  `msgfmt --desktop`. Edit the `.in` files, never the generated entries. The `kiro-*` script round (above) added
  the `.mo` under the same domain.
- The existing hand-written GenericName/Comment translations seeded the `.po` files. Spanish Comments moved to "tú"
  per the register rules. Localised Keywords keep the English terms after the local ones, so an English search
  still finds the entry in every language.
- The link entries' Comment is the URL and stays untranslated (4 empty msgstr per language, on purpose).
- `check_nvidia` (kiro-audit): with an NVIDIA GPU it checks `nvidia-open-dkms` + `nvidia-utils`, else
  `nvidia-580xx-dkms` + `nvidia-580xx-utils` (the two kiro-hwd profiles), else passes when `/sys/module/nouveau`
  exists, else warns once. The finding stays English like the other findings.
- `.codespellrc` skips the generated entries and the catalogs; the English `.in` sources are still checked.
- Second pass by a fresh Claude reviewer: 17 findings, all taken. The Czech "přehled" (overview) became "zpráva"
  (report). The half-English "Probe" in German and Dutch became "Analyse". The Dutch keyword "uitgaven" (reads as
  "expenses") became "versies". The rest were minor fixes in hu, ro, fr and it.

### Files Modified
- `etc/systemd/system.conf.d/10-kiro-system.conf`
- `po/make-mo.sh` (new), `po/desktop/*.desktop.in` (new, 7), `po/*.po` (new, 16), `po/kiro-system-files.pot`,
  `po/LINGUAS`
- `usr/share/applications/kiro-{audit,sysinfo,probe-report,link-website,link-releases,link-discussions,link-code}.desktop`
- `.codespellrc`
- `usr/local/lib/kiro-common.sh`, `usr/local/bin/kiro-*` (all 26), `usr/share/locale/*/LC_MESSAGES/kiro-system-files.mo`
  (new, 16)
- `tests/check.sh` (new), `up.sh`
- `usr/local/bin/kiro-audit`, `usr/share/man/man8/kiro-audit.8`
- `po/polkit-gnome/nl.po` (new), `usr/share/locale/nl/LC_MESSAGES/polkit-gnome-1.mo` (new), `po/make-mo.sh`
- `CLAUDE.md`, `CHANGELOG.md`

## 2026.10.20

### What Changed
- `kiro-audit` Plasma theme warnings now name the active look-and-feel. They always said "Kiro-Sweet wants …", even
  when the values checked came from another theme (seen on a Layan install).

### Technical Details
- The two `warn` lines in the visual-inventory loop print `${lnf_id}` (the matched look-and-feel id) instead of the
  hardcoded `Kiro-Sweet`.

### Files Modified
- `usr/local/bin/kiro-audit`
- `CHANGELOG.md`

## 2026.10.10

### What Changed
- `kiro-audit` accepts the new KiroTux login theme id `simplicity-kirotux` (the KiroTux SDDM theme is now one
  neutral theme for every edition). Older KiroTux installs keep `simplicity-hyprland`, which is still accepted, so
  neither shows a false "SDDM theme not set" warning.
- **KiroTux keeps `[kirotux_repo]` when pacman.conf is reset.** `kiro-fix-pacman-conf` copies the Kiro default
  pacman.conf, which has no `[kirotux_repo]`, so on a KiroTux install the KiroTux packages that stay installed
  (kirotux-thunar, the SDDM theme) silently stopped getting updates. After the copy it now puts the section back,
  before `[nemesis_repo]`. Kiro itself is unchanged.
- New `kiro-keep-kirotux-repo` (+ man page): the same repair as a command, for ATT's reset buttons and
  `kiro-audit --fix`. No-op on Kiro and when the section is already there.
- `kiro-audit` checks on KiroTux that `[kirotux_repo]` exists and comes before `[nemesis_repo]` (`--fix` restores
  it), and verifies its signatures like `nemesis_repo`.

### Technical Details
- `kiro-common.sh`: `is_kirotux` ("kirotux" in `/etc/os-release`, or `ISO_CODENAME=kirotux` in `/etc/dev-rel`,
  which survives the install; os-release is Arch's own file today) and `ensure_kirotux_repo` (awk insert before
  `[nemesis_repo]`, else append; idempotent). `download_pacman_conf` calls it too. kiro-audit stays
  self-contained, so it carries its own copy of `is_kirotux`.
- Tested on a copy of `usr/local/share/kiro/pacman.conf`: Kiro unchanged; KiroTux gets the block in the same place
  as the KiroTux ISO's pacman.conf; a second run adds nothing; `pacman-conf` parses the result.

### Files Modified
- `usr/local/bin/kiro-audit`, `usr/share/man/man8/kiro-audit.8`
- `usr/local/bin/kiro-fix-pacman-conf`, `usr/share/man/man8/kiro-fix-pacman-conf.8`
- `usr/local/bin/kiro-keep-kirotux-repo`, `usr/share/man/man8/kiro-keep-kirotux-repo.8` (new)
- `usr/local/lib/kiro-common.sh`

## 2026.10.05

### What Changed
- **Folders open in Thunar** on every Kiro and KIROTUX desktop, X11 and Wayland. With no default set, opening a folder
  (a browser's download list, "Show in folder", …) started Disk Usage Analyzer: baobab is on the ISOs, declares
  `inode/directory` too and comes first alphabetically. New `/usr/share/applications/mimeapps.list` makes Thunar the
  default.

### Technical Details
- The lowest-priority `mimeapps.list` in the freedesktop lookup order: the user's `~/.config/mimeapps.list` (also what
  Kirotux Hyprland Premium's Default apps writes), `/etc/xdg` lists and a desktop's own list in the same folder
  (Plasma's `kde-mimeapps.list` → Dolphin) all still win.
- Tested on a QEMU kiro-hyprland-dms install: `xdg-mime` and `gio mime` give `thunar.desktop` with
  `XDG_CURRENT_DESKTOP` set to Hyprland, sway or empty (X11 window managers); a stand-in `kde-mimeapps.list` still
  wins under `XDG_CURRENT_DESKTOP=KDE`. Replaces the Hyprland-only file tried in kiro-wayland-dotfiles the same day.

### Files Modified
- `usr/share/applications/mimeapps.list` (new)

## 2026.10.04

### What Changed
- `kiro-audit` no longer warns about the login theme on the Hyprland ISO. Its SDDM check only accepted
  `edu-simplicity`, so a Hyprland install, which uses the `simplicity-hyprland` theme, always showed
  "SDDM theme not set to edu-simplicity" even though the theme was right.

### Technical Details
- `check_sddm` now greps the SDDM config for `edu-simplicity` or `simplicity-hyprland` and reports which one it
  found. The warning is kept for any other theme. Tested on a Hyprland install: 132 PASS, 0 WARN, 0 FAIL.

### Files Modified
- `usr/local/bin/kiro-audit`
- `usr/share/man/man8/kiro-audit.8`

## 2026.10.03

### What Changed
- `kiro-enable-ssh` now prints the machine's IP address as its last line, so you can connect right away
  without looking it up with `ip a`.
- `etc/modprobe.d/nvidia.conf`: comment only. `NVreg_UsePageAttributeTable=1` is now documented as a closed-module
  option (580xx/390xx). The open module logs "unknown parameter ... ignored" for it at boot, which is harmless.
  Found on an RTX 3070 test desktop.

### Technical Details
- Uses the `src` field of `ip -4 route get` to a public address: the address of the interface that
  carries the default route, which is the one other machines on the LAN reach. `ip route get` only does a
  route lookup and sends no packets. Prints "unknown (no network route)" when there is no route.
- The PAT option stays: modprobe options can't target one nvidia module flavour, and removing it would drop the
  tweak for closed-driver users just to silence a cosmetic log line.

### Files Modified
- `usr/local/bin/kiro-enable-ssh`
- `etc/modprobe.d/nvidia.conf`
- `CHANGELOG.md`

## 2026.10.01

### What Changed
- `60-ioschedulers-tuning.rules` now only sets `io_poll_delay` on whole NVMe disks. The glob
  `nvme[0-9]*n[0-9]*` also matched partitions (`nvme0n1p1`…), so udev logged "Could not chase sysfs
  attribute ... queue/io_poll_delay" at priority 3 once per partition on every boot. Seen on a v26.10.01
  live boot on an NVMe laptop. Same bug and fix as `60-io-scheduler.rules` on 2026.09.28.
- Removed the backlight rule from `64-gpu-optimization.rules`. It wrote `raw` to the backlight's `type`
  attribute, which the kernel exposes read-only, so it never worked and logged "Failed to write "raw" to
  sysfs attribute "type" ... Permission denied" at priority 3 on every laptop boot.
- AMD OverDrive is now opt-in. `modprobe.d/amdgpu.conf` set `ppfeaturemask=0xffffffff` on every install,
  so every machine with an AMD GPU booted with a kernel tainted "S" (CPU_OUT_OF_SPEC) and the
  "Overdrive is enabled, please disable it before reporting any bugs" warning, plus the GPU-reset risk the
  file itself documented for early Vega and Navi 10/14. Seen on a Yoga 510 (Radeon R5 M330). The line is
  now commented out with opt-in instructions for CoreCtrl/LACT users.
- Then removed `60-ioschedulers-tuning.rules` altogether. Its only rule set NVMe `io_poll_delay`, and the
  kernel ignores that setting now that hybrid polling is gone from the block layer (on 7.2 it reads `-1`
  straight after the rule writes `0`). Everything else in the file was comments. `kiro-verify` and `kiro-audit` no longer
  expect it.

### Technical Details
- Added `ENV{DEVTYPE}=="disk"`: partitions have no `queue/` directory. Checked with `udevadm verify`.
- `type` (raw / platform / firmware) only reports which interface the backlight uses; it is 0444 and can't
  be changed. Brightness smoothing is a desktop-side feature, not something udev can set.
- Verified on kernel 7.2 only; the removal predates the 6.18 linux-lts, so no Kiro kernel loses a working
  tweak. On upgrade pacman deletes the file from installed systems because the package no longer ships it.

### Files Modified
- `etc/udev/rules.d/60-ioschedulers-tuning.rules`
- `etc/udev/rules.d/64-gpu-optimization.rules`
- `etc/modprobe.d/amdgpu.conf`
- `etc/udev/rules.d/60-ioschedulers-tuning.rules` (deleted)
- `usr/local/bin/kiro-verify`
- `usr/local/bin/kiro-audit`

## 2026.09.28

### What Changed
- Added `ruff.toml` pinning ruff to the classic rule set. ruff 0.16 widened its implicit rules, so the
  global pre-commit hook started rejecting commits over untouched code (BLE001, PLW1510, I001, ...).
- `60-io-scheduler.rules` now only targets whole disks. The globs also matched partitions (`sdb1`,
  `nvme0n1p1`, `vda1`), so udev tried to set a scheduler on them and logged "Could not chase sysfs
  attribute ... queue/scheduler" at priority 3 on every boot/hotplug — seen on a v26.10.01 test install
  with a USB stick plugged in.

### Technical Details
- Same file as archlinux-tweak-tool: `line-length = 120`, `select = ["E4", "E7", "E9", "F"]`, `E402`
  ignored for `gi.require_version()`. `ruff check .` passes with no code changes.
- Added `ENV{DEVTYPE}=="disk"` to all five scheduler rules. Partitions have no `queue/` directory; the
  SSD/HDD rules failed silently on their `rotational` test, but the NVMe, virtio and USB rules assigned
  unconditionally. Checked with `udevadm verify`.

### Files Modified
- `ruff.toml` (new)
- `etc/udev/rules.d/60-io-scheduler.rules`

## 2026.09.24

### `up.sh` / `setup.sh` re-synced from the Kiro-HQ canonical templates

**What Changed**

Both maintainer scripts now match the canonical copies byte for byte: a Purpose/Why header on each,
a guard in `up.sh` that aborts if a generated `keybindings.html`/`.pdf` is tracked, and an optional
`COMMIT_MSG` override for the commit message (default stays `update`).

**Technical Details**

Maintainer-only scripts — neither is installed by the package, so no rebuild is needed.

**Files Modified**

- `up.sh`
- `setup.sh`
- `CHANGELOG.md`

## 2026.09.17

### `68-sound-power.rules`: alsactl restore ran without a shell

**What Changed**

The ALSA-restore rule passed shell syntax to a bare `RUN+=`:

```
RUN+="/usr/bin/alsactl restore 2>/dev/null || true"
```

udev does **not** run `RUN+=` through a shell, so `2>/dev/null`, `||` and `true` were
handed to `alsactl` as literal argv. `alsactl restore` treats the first argument as a
card name, fails with exit 19 (ENODEV), and the `|| true` that was meant to swallow it
never ran. Every boot logged:

```
(udev-worker)[344]: card0: Process '/usr/bin/alsactl restore 2>/dev/null || true' failed with exit code 19.
```

Now wrapped in `bash -c`, matching the four other rules in the same file, which already
did this correctly.

**Technical Details**

Confirmed on a fresh v26.09.17 install rather than inferred: `/usr/bin/alsactl restore`
alone exits 0, while `/usr/bin/alsactl restore '2>/dev/null' '||' true` exits 19 —
exactly the code in the journal. `udevadm verify` passes on the amended file. This was
the only rule in `/etc/udev/rules.d/` using shell operators outside a `bash -c` wrapper.

Found by a `/kiro-syscheck` run against the VM.

**Files Modified**

- etc/udev/rules.d/68-sound-power.rules
- CHANGELOG.md

## 2026.09.15

### `kiro-audit`, `kiro-verify`, `kiro-diag` gained `--json` output

**What Changed**

All three diagnostic commands now accept a `--json` flag that emits a single JSON document
on stdout instead of colored text — one per-check `{component, status, message}` object plus
a summary block, so ATT, `kiro-report`, or a future local-AI-explains-diagnostics layer can
consume the results without scraping/regexing terminal output.

**Technical Details**

- Added `json_escape()` and `json_component()` to `kiro-common.sh`. `json_component()` walks
  the bash `FUNCNAME` call stack to find the nearest `check_*`/`section_*` frame, so every
  existing `pass()`/`fail()`/`warn()` (`kiro-audit`), `ok()`/`ko()`/`warn_check()`/`skip_check()`
  (`kiro-verify`), and `_field()` (`kiro-diag`) call gets a correct JSON `"component"` tag with
  **zero changes to any of the ~40 check/section function bodies** — only the shared result
  helpers themselves branch on a new `JSON_MODE` flag.
- `kiro-audit` is self-contained (does not source `kiro-common.sh`), so it carries its own copy
  of `json_escape`/`json_component`, following the same "keep in sync" precedent already used
  for its local `ensure_root()`.
- `log_section`/`log_subsection`/`log_info`/`log_success`/`log_warn` (shared and kiro-audit's
  local copies) now no-op under `JSON_MODE=true`, so per-check narrative banners don't leak
  into the JSON stdout stream. `log_error` (the ERR-trap handler) is untouched — kept visible on
  a real script bug rather than silenced.
- A few checks print raw external-command output directly (an `lsblk`/`df`/`sensors` table in
  `kiro-diag`; a `journalctl`/`dmesg`/`systemctl --failed` detail dump after a `warn`/`fail` in
  `kiro-verify`/`kiro-audit`; 8 uncounted `INFO`-labeled lines in `kiro-audit`, e.g. LUKS cipher
  info). These fell outside the pass/fail/`_field` hook, so each was given a small local
  `JSON_MODE` branch — either folded into the result's `message` field or (for `kiro-audit`'s
  bare `INFO` echoes) routed through two new `info()`/`info_warn()` helpers. Human-mode output
  is byte-for-byte unchanged in every case.
- Exit codes are unchanged in all three scripts — `--json` only changes what's printed, not the
  process return code, so existing callers checking `$?` are unaffected.

**Files Modified**

- `usr/local/lib/kiro-common.sh`
- `usr/local/bin/kiro-audit`
- `usr/local/bin/kiro-verify`
- `usr/local/bin/kiro-diag`
- `CHANGELOG.md`

### `kiro-verify` false-fail on `netdev_budget_usecs` sysctl check

**What Changed**

`check_sysctl()` was reporting a hard fail for `net.core.netdev_budget_usecs`, showing
`sysctl`'s own usage/help text as the "actual" value instead of a number.

**Technical Details**

- `/etc/sysctl.d/99-kiro-optimizations.conf` deliberately prefixes that one key with `-`
  (`-net.core.netdev_budget_usecs = 2000`) — standard `sysctl.d(5)` syntax meaning "don't fail
  the unit if this key is missing," needed because linux-lts (`CONFIG_HZ=300`) rejects the write.
- `check_sysctl()`'s line parser stripped whitespace but not that leading `-`, so it ran
  `sysctl -n -net.core.netdev_budget_usecs`. `sysctl` read the leading dash as an unknown option
  and printed its usage text to stdout, which slipped past the `2>/dev/null` and got compared as
  the "actual" value, always mismatching.
- Fix: strip the leading `-` from `$key` right after extraction (`key="${key#-}"`), before both
  the `sysctl -n` query and the pass/fail message.

**Files Modified**

- `usr/local/bin/kiro-verify`
- `CHANGELOG.md`

## 2026.09.14

### `kiro-audit` now checks for the `10-archiso.conf` sshd leftover

**What Changed**

`check_calamares_cleanup()` gained a sixth archiso-leftover check, for
`/etc/ssh/sshd_config.d/10-archiso.conf`, with a matching `apply_fix` remediation.

`sshd_config.d` is **first-match-wins**, so a leftover `10-` file overrides the hardened defaults in
`99-archlinux.conf` and restores `PermitRootLogin yes` + `PasswordAuthentication yes`. It was the
highest-severity of the six live-only artifacts and the only one the audit did not cover.

**Technical Details**

- `kiro_final`'s `paths_to_remove` list has six security-relevant entries; `kiro-audit` mirrored
  exactly five of them (`.automated_script.sh`, `.zlogin`, the `getty@tty1` drop-in, `g_wheel`,
  `49-nopasswd_global.rules`). This closes the gap.
- **Current installs were never exposed.** `kiro_final` has removed the file at install time since
  `84d9ca7` (2026-05-19); an installed VM was verified to carry only `20-systemd-userdb.conf` and
  `99-archlinux.conf`. The residual case is systems installed from a **v26.05.01 or older** ISO —
  which is exactly why the other five checks exist.
- Verified on a throwaway VM rather than reasoned about: baseline `PASS`, file planted → `FAIL` plus
  the `FIX?` offer, `--fix` → file removed, re-audit → `PASS`. `sshd` was deliberately **not**
  reloaded while the file existed; creating and auditing it is inert, reloading would have genuinely
  enabled root login on the VM.
- **Corrects an earlier CHANGELOG claim.** The 2026-07 entry announcing `--fix` said "8 fixable
  checks wired: 6 archiso leftover file/dir deletions (`10-archiso.conf`, ...)". That was an
  overcount — only five ever shipped, and `10-archiso.conf` was named but never wired. The old entry
  is left as written; the correction is recorded here.

**Files Modified**

- `usr/local/bin/kiro-audit`
- `CHANGELOG.md`

## 2026.09.12

### `netdev_budget_usecs` no longer fails `systemd-sysctl` on linux-lts

**What Changed**

`net.core.netdev_budget_usecs = 2000` in `etc/sysctl.d/99-kiro-optimizations.conf` gained a `-`
prefix, which tells `systemd-sysctl` to skip the key on failure instead of failing the unit.

On **linux-lts the write is rejected**, and one rejected key makes the whole
`systemd-sysctl.service` unit end in `failed` on every boot — visible in `systemctl --failed` and
counted by `kiro-audit` as `FAIL 1 failed systemd unit(s)`.

**Technical Details**

- The kernel enforces a floor of **2 jiffies**, i.e. `2 * (1000000 / CONFIG_HZ)`:
  - `CONFIG_HZ=1000` (linux-zen, linux-cachyos) → floor 2000us, so `2000` is accepted — exactly at
    the limit.
  - `CONFIG_HZ=300` (linux-lts) → floor **6666us**, so `2000` is rejected.
- Probed on a linux-lts 6.18.51 install to find the boundary rather than inferring it:
  `1000 / 2000 / 4000` rejected, `8000 / 10000 / 20000` accepted, running default 6666.
- **Why this went unnoticed.** Every previous install test booted a 7.2.4 HZ=1000 kernel
  (linux-cachyos or linux-zen), where the value sits precisely on the floor and succeeds. It first
  surfaced on 2026-09-12 when a `linux-lts linux-zen` ISO was installed with **lts as the primary**
  kernel — a pairing built to test the boot-entry sort-key work, which incidentally became the first
  install to boot lts. The upcoming October `linux linux-lts` pairing would have shipped it.
- The blast radius was limited: `systemd-sysctl` continues past a rejected key, so
  `netdev_budget = 300`, `vm.swappiness = 150` and `netdev_max_backlog = 5000` all applied. The cost
  was a permanently failed unit, not lost tuning.
- `-` chosen over the alternatives deliberately: dropping the line loses the 2ms intent on HZ=1000
  kernels, and raising it to a universally valid `8000` abandons that intent everywhere. The prefix
  keeps the tuning where the kernel accepts it and stays quiet where it does not.
- **Verified on the failing kernel**: with the prefix applied and the unit restarted,
  `systemd-sysctl.service` reports `active`, `systemctl --failed` is empty, and the other keys are
  still in effect.

**Files Modified**

- `etc/sysctl.d/99-kiro-optimizations.conf`

### New `kernel-install` plugin: the primary kernel's boot entry sorts first

**What Changed**

Adds `etc/kernel/install.d/95-kiro-sort-key.install`. After Arch's `90-loaderentry` writes a
boot-loader-specification entry, this plugin rewrites that entry's `sort-key` — `kiro-0` for the
primary kernel, `kiro-1` for every other kernel.

It exists because systemd-boot's `default <machine-id>*` glob resolves to the **first entry in
sort order**, and `90-loaderentry` derives its sort-key from `IMAGE_ID` in `/etc/os-release`.
Kiro ships `IMAGE_ID=kiro`, so every installed kernel got the identical key `kiro` and the tie
fell to the version string — making which kernel boots by default a coincidence rather than a
choice. Differentiating the keys settles it deterministically.

**Technical Details**

- The primary kernel package is read from `/etc/kiro/primary-kernel`, written at install time by
  the Calamares `kiro_kernel` module (the kernel the live session actually booted).
- The incoming kernel version is mapped back to its package via
  `/usr/lib/modules/<version>/pkgbase`. This is the only mapping that works for **all** kernels:
  the plain `linux` package builds `<ver>-arch1-N`, which carries no package name, so no amount
  of suffix matching can identify it.
- Running as a `kernel-install` plugin rather than a pacman hook is the point — `kernel-install`
  invokes it on every kernel add, so the choice survives kernel upgrades and newly installed
  kernels with no extra machinery.
- **Exits 0 on every inapplicable path** (non-`add` command, non-BLS layout, missing
  `primary-kernel`, missing `pkgbase`). A non-zero exit would make `kernel-install` report a
  failed kernel installation, turning a missing optional file into a pacman error during an
  ordinary upgrade. For the same reason it deliberately omits `set -e` — recorded in
  [Kiro-HQ/TEMPLATE_EXCLUSIONS.md](../../Insync/Kiro/Kiro-HQ/TEMPLATE_EXCLUSIONS.md).
- Handles boot counting: the entry file may be `<token>-<version>+<tries>.conf`, so both spellings
  are matched. Appends a `sort-key` line when the entry has none rather than assuming one exists.
- Tested against six cases in a sandbox before shipping: primary = `linux` (the October pairing),
  primary = `linux-zen`, an entry with no `sort-key` line, a boot-counting `+3` entry name, a
  missing `primary-kernel` file, and the `remove` command. All behaved as intended.

**Files Modified**

- `etc/kernel/install.d/95-kiro-sort-key.install` (new)

## 2026.08.23

### `kiro-audit` — drop the other-distro name from the hardening section

**What Changed**

The audit section headed `Garuda imports (2026-05-28)` named another distribution in
user-visible output. The five checks it runs are Kiro's own configuration now, so the section
is renamed to describe what it verifies instead of where the ideas came from. No check logic,
threshold, or path changed — output text and one function name only.

**Technical Details**

- `check_garuda_imports()` renamed to `check_hardening_tuning()` (definition + call site in `main`).
- Section header now reads `Hardening & tuning (2026-05-28)`; the date is kept so the block still
  maps to the batch it was added in.
- Removed the `See: kiro-iso/docs/garuda-comparison-2026-05-28.md` comment — that file does not
  exist in `kiro-iso/docs/`, so it was a dead pointer.
- The five checks are unchanged: systemd-oomd drop-ins + unit state, `blacklist-intel-me.conf`
  (mei/mei_me), `bluetooth-usb.conf` (btusb reset=1), `disable-zswap.conf` + runtime zswap state,
  and NetworkManager `unmanaged-lo.conf`.

Same pass: the kernel-agnostic rule in `CLAUDE.md` referred to the batch by the source distro's
name; it now calls them "the 5 hardening/tuning imports" with the same five items listed. `CLAUDE.md`
is a tracked file in a public repo, so that line was published.

Same pass again for the shipped configs: the seven files that make up those five imports each
opened with an "Adopted from <distro>'s …" header and a `See: kiro-iso/docs/garuda-comparison-2026-05-28.md`
pointer to a file that was never committed. Attribution lines and the dead pointer removed; every
"why", tradeoff, and kernel-agnostic note kept verbatim. These files install to `/etc` on every
Kiro system, so they were the most widely published copy of the name.

Two prose lines rewritten rather than deleted: the oomd `DefaultMemoryPressureDurationSec` comment
now justifies 20s on its own merits, and the Intel-ME blacklist rationale now says "common
privacy-hardening defaults (Whonix, Tails)".

Historical CHANGELOG entries from 2026-05-28 are deliberately left as they are — they record what
actually happened at the time.

**Files Modified**

- `usr/local/bin/kiro-audit`
- `CLAUDE.md`
- `etc/systemd/oomd.conf.d/10-kiro-oomd.conf`
- `etc/systemd/system/system.slice.d/10-kiro-oomd-per-slice.conf`
- `etc/systemd/user/slice.d/10-kiro-oomd-per-slice.conf`
- `etc/modprobe.d/blacklist-intel-me.conf`
- `etc/modprobe.d/bluetooth-usb.conf`
- `etc/NetworkManager/conf.d/unmanaged-lo.conf`
- `etc/tmpfiles.d/disable-zswap.conf`

## 2026.08.22

### `kiro-audit` — stop reporting a false microcode FAIL on real metal

**What Changed**

`check_microcode()` reported `FAIL  No microcode image found in /boot` on a correctly
configured real-metal install. The check only looked for a standalone `/boot/intel-ucode.img`
or `/boot/amd-ucode.img`, and only excused their absence inside a VM. Arch's `microcode`
mkinitcpio hook embeds the vendor blob in the initramfs **early cpio** instead, which makes the
standalone image unnecessary — so every real machine using the modern hook layout failed a check
it was actually passing.

Caught on a v26.08.22 real-metal install: `intel-ucode 20260812-1` installed,
`kernel/x86/microcode/GenuineIntel.bin` present in the early cpio, and the kernel log showing
`microcode: Updated early from: 0x000000e2` to `Current revision: 0x00000100` — microcode
demonstrably loading while the audit called it missing.

**Technical Details**

- New `microcode_in_initramfs()` helper: requires `microcode` in the `HOOKS=` line of
  `/etc/mkinitcpio.conf`, then confirms with `lsinitcpio --early` that a non-fallback initramfs
  really carries `kernel/x86/microcode/`. Config alone is not treated as proof — the blob has to
  be in the image.
- `check_microcode()` gains that branch **before** the VM escape hatch, so a VM using the hook is
  now reported accurately rather than being waved through as "expected in a VM".
- Deliberately not "fixed" by reinstalling `intel-ucode`: `/boot/intel-ucode.img` is absent
  precisely because `kiro_ucode`'s anti-downgrade guard correctly skips the `pacman -U`, and that
  file is unused under the hook layout. `pacman -Qkk` flagging it as one altered file is cosmetic.

**Files Modified**
- `usr/local/bin/kiro-audit`

### What Changed
- **Removed the orphaned `kiro-install-tools` documentation.** The script itself was
  deliberately deleted on 2026-06-01 (commit `26bbee9`, which touched nothing else), but its
  man page and its row in the README survived the removal. The result was a package that
  shipped `man kiro-install-tools` describing a command that does not exist anywhere — not in
  this repo, not on a built system. `man -w kiro-install-tools` resolved; `command -v` did not.
- Found by `/kiro-check` while auditing the installed system; the man-page-without-binary sweep
  that caught it has been added to the check so the class of defect can't recur silently.

### Technical Details
- Deleted `usr/share/man/man8/kiro-install-tools.8`.
- Dropped the `kiro-install-tools` row from the command table in `README.md`.
- Historical `CHANGELOG.md` references to the script are left as-is — they are an accurate
  record of when it existed.
- **`skell.8` is not affected and is not an orphan**: `usr/local/bin/skell` is a real symlink to
  `kiro-skell`, and `skell.8` documents that alias deliberately. Only `kiro-install-tools.8`
  pointed at nothing.

### Files Modified
- `usr/share/man/man8/kiro-install-tools.8` (deleted)
- `README.md`

## 2026.07.19

### What Changed
- **`kiro-report` now includes the `kiro-audit` findings.** The report already
  covered every input a maintainer needs to debug a user's system remotely —
  kernel, drivers, journal, failed units, hardware, recent pacman transactions —
  with one exception: Kiro's own install-correctness audit was absent. That is
  arguably the highest-signal section for a *Kiro* install (archiso leftovers,
  kernel/mkinitcpio sanity, expected units), so a report could look clean while
  `kiro-audit` was flagging the actual cause. Closes the long-open "support-probe
  sufficiency" question — the probe now collects the full checklist.

### Technical Details
- New `section_audit()` in `usr/local/bin/kiro-report`, called from
  `build_report()` between `section_debug` and `section_calamares` (failure
  evidence first, then install correctness, then the install log).
- **FAIL/WARN lines only, plus counts.** A full `kiro-audit` run is mostly `PASS`
  output; pasting all of it on Discussions would bury the real findings. `PASS`
  and `FIX?` hint lines are filtered out.
- **Live-ISO guard mirrors kiro-audit's own.** `kiro-audit` audits an *installed*
  system and bails on `/run/archiso` by design. The section skips there and says
  so rather than passing `--force`, which would emit failures for things that
  don't apply to a read-only squashfs.
- **Two robustness details:** `kiro-audit` exits non-zero when it finds failures,
  so the capture is `|| true`-guarded (the script runs `set -Euo pipefail`); and
  the output is ANSI-stripped before matching, so the `FAIL`/`WARN` match can't
  break on a stray escape even though colors are already off in a pipe.
- Verified both paths against a simulated `kiro-audit` under `set -Euo pipefail`:
  mixed output → correct counts, `PASS`/`FIX?` excluded, colors stripped;
  all-pass output → zero counts, "(none — all checks passed)", exit 0.
- Man page `kiro-report.8` collection list updated with the new bullet.

### Files Modified
- `usr/local/bin/kiro-report`
- `usr/share/man/man8/kiro-report.8`
- `CHANGELOG.md`

## 2026.07.17

### What Changed
- **Added a `skell` short alias for `kiro-skell`** — users kept reaching for the
  unprefixed name (`man skell`, `skell --help`). Both now work: `skell` is a real
  command and `man skell` opens a full page.

### Technical Details
- Created `usr/local/bin/skell` as a relative symlink to `kiro-skell`. The script
  was already written to run under any filename (every user-facing string uses
  `$(basename "$0")`), so `skell --help`, `skell -v`, and `skell --dry-run` all
  print `skell` throughout with no code changes.
- Wrote a full-substance `usr/share/man/man8/skell.8` (not a `.so` redirect) so
  `man skell` documents the command in its own name: DESCRIPTION with Scoped
  backup / Overwrite step / Interaction subsections, OPTIONS, FILES, EXAMPLES
  (including TTY recovery), EXIT STATUS, and a NOTES section flagging it as a
  symlink to `kiro-skell(8)`.

### Files Modified
- `usr/local/bin/skell` (new symlink → `kiro-skell`)
- `usr/share/man/man8/skell.8` (new)

## 2026.07.07

### What Changed
- **Fixed `kiro-xlibre-swap` PGP-key handling** — installing XLibre failed at the
  package-integrity step with `signature ... is unknown trust` and pacman offered to
  delete every downloaded `xlibre-*` package. The XLibre signing key was never
  locally signed, so the swap could not complete.

### Technical Details
- Root cause was a **wrong key ID**: the script hardcoded `73580DE2EDDFA6D6`, which
  is the Artix Linux `artist` packaging key, not XLibre's. Because that key already
  exists and is trusted in the keyring, the guard
  `if ! pacman-key -f "${XLIBRE_REPO_KEY}"` evaluated false and skipped the whole
  import + local-sign block, leaving the real XLibre key untrusted.
- Corrected the key to the full fingerprint of "XLibre for Arch Linux Maintainers"
  — `0C92313001CFCA27627B9098B97F7C613F359424` (resolves to signing subkey
  `6A87EB02CFBFDB4F`).
- Replaced the key-acquisition method: the old `curl "$URL/0x<key>.gpg" | pacman-key
  --add` targeted a file the repo does not publish (the repo dir holds only
  `xlibre.db*`/`xlibre.files*`). Now uses `pacman-key --recv-keys` from the default
  keyserver — exactly how pacman itself fetches it — then `--lsign-key`.
- Made receive + local-sign run **unconditionally** (both are idempotent). Gating on
  key *existence* was the bug: pacman's transaction-time import prompt can leave the
  key present but at unknown trust, so a presence check passes while the key is still
  untrusted.
- Updated the moved domain `x11libre.net` → `xlibre.net` (the old host now only
  301-redirects) across the script, help text, and man page.
- Verified end-to-end on the Kiro VM from a cleaned keyring: `--recv-keys` imports,
  `--lsign-key` is idempotent across re-runs, and `pacman -Sw xlibre-xserver` passes
  the integrity check that previously failed.

### Files Modified
- `usr/local/bin/kiro-xlibre-swap`
- `usr/share/man/man8/kiro-xlibre-swap.8`

## 2026.07.03

### What Changed
- **Added `kiro-xlibre-swap`** — a new admin tool letting users switch the running
  system between stock `xorg-server` and XLibre (https://xlibre.net, a drop-in fork
  of X.Org), or switch back. Presents a menu (install / restore / check status) and
  can also be driven non-interactively.

### Technical Details
- Installs XLibre from x11libre.net's own official signed `[xlibre]` pacman repo,
  added/removed via `append_repo_to_pacman`/`remove_repo_from_pacman` from
  `kiro-common.sh`, rather than through the AUR `xlibre-*-bin` packages — those were
  found to be a stale third-party wrapper pinned to abandoned version numbers that
  404 against x11libre.net's current repo layout.
- Every installed `xf86-*` driver package (and any `xorg-server-<suffix>`
  subpackage) is mapped to its `xlibre-*` counterpart and installed alongside
  `xlibre-xserver` + `xlibre-input-libinput`, per x11libre.net's own documented
  install method — `xlibre-xserver` provides `xorg-server` as a virtual package so
  dependents (SDDM, WMs) keep resolving.
- Backs up `pacman -Qe` output and `/etc/pacman.conf` before making changes;
  `--rollback` reverses both the package swap and the `[xlibre]` repo entry.
- `--status` (and menu option 3) reports which server is actually active via
  `pacman -Qo /usr/lib/Xorg` and `/usr/lib/Xorg -version` (calling the binary
  directly, not the `Xorg` PATH entry — that resolves to the suid `Xorg.wrap`, which
  refuses to run outside an active console session even for `-version`). Requires no
  root, unlike options 1/2.
- Follows the `kiro-enable-ssh` pattern: sources `/usr/local/lib/kiro-common.sh`,
  uses `ensure_root` (skipped for the read-only status check) and
  `execute_or_dryrun` for `--dry-run` support.

### Bug Fixes (found during interactive testing on a VirtualBox VM)
- **`ensure_root` re-exec dropped the interactively-chosen option** — picking 2)
  Restore Xorg at the menu prompt, then entering the sudo/pkexec password, looped
  back to an empty menu instead of proceeding. `ensure_root "$@"` re-execs the
  script via `sudo`/`pkexec` using the *original* command-line args, which are
  empty when the choice came from the interactive prompt rather than a flag. Fixed
  by building an explicit `reexec_args` array (`choice` + `--dry-run` if set) and
  passing that to `ensure_root` instead of `"$@"`.
- **`--dry-run` silently mutated `/etc/pacman.conf` for real** — `append_repo_to_pacman`
  and `remove_repo_from_pacman` (`kiro-common.sh`) have no `DRY_RUN` awareness at
  all; calling them unconditionally meant `--xlibre --dry-run` / `--rollback
  --dry-run` would actually add/remove the `[xlibre]` repo entry despite the
  documented "no changes will be made" promise — worse, `confirm_with_dryrun`
  auto-confirms in dry-run mode, so this happened with no prompt at all. Fixed by
  explicitly branching on `DRY_RUN` around both calls (and around
  `backup_package_list`'s write) instead of relying on the shared helpers.
- Fixed the X-server version banner match: XLibre's `-version` banner is
  `XLibre X Server`, not `X11Libre` — the wrong string also happened to
  substring-match the report-a-bug URL in the same output
  (`.../X11Libre/xserver`), causing `check_x_server_status` to report a garbage
  "Binary reports" line instead of the real banner.
- Choosing menu option 3 (status) after status was made to auto-display at
  script start had become a silent no-op — fixed so picking it explicitly still
  shows the check again, since a user who chose it expects to see output.
- **`--rollback` failed with "unresolvable package conflicts detected"** on real
  VM testing: `pacman -S --noconfirm xorg-server xf86-input-libinput ...` hit a
  cross-conflict between `xf86-input-libinput` and the ABI version
  `xlibre-xserver` provides, whose removal prompt defaults to `N` — `--noconfirm`
  picks that default instead of resolving it, aborting the whole transaction
  (confirmed atomically rolled back, no partial damage). Fixed by explicitly
  removing every installed `xlibre-*` package (`pacman -Rdd --noconfirm`) before
  reinstalling Xorg's packages, rather than relying on `pacman -S`'s conflict
  auto-resolution. Applied the same defensive removal to `install_xlibre()` for
  `xorg-server-*`/`xf86-*` packages, even though that direction worked in
  testing — the same conflict-prompt-default asymmetry could bite users with
  different driver combos (NVIDIA/AMD) not covered by this Intel-only VM test.
- **The base `xorg-server`↔`xlibre-xserver` conflict has the exact same
  no-confirm-defaults-to-no problem** as the driver-level conflict above —
  confirmed on a second real-VM failure ("xlibre-xserver and xorg-server are in
  conflict. Remove xorg-server?" aborted the whole install). Extended
  `install_xlibre()`'s explicit pre-removal to include the base `xorg-server`
  package itself, not just its `xf86-*`/`xorg-server-<suffix>` drivers.
- **Found and fixed a serious, previously-undetected bug**: every
  `mapfile -t arr < <(pacman -Qq | grep ... [| while read ...])` call in this
  script silently corrupted its own result whenever the `grep` found zero
  matches (a completely normal case — e.g. no extra `xf86-*` drivers
  installed). Root cause: under this script's `pipefail` + the global ERR trap
  (`kiro-common.sh`), a `grep` returning no-match makes the whole pipeline
  report non-zero, which fires the ERR trap *inside* the process-substitution
  subshell; since `log_error()` writes its banner via plain `echo` to stdout
  (not stderr), that banner text got captured by `mapfile` right alongside the
  real output, injecting garbage "package names" — reproduced live: a real run
  had `pacman -S` reject the literal error-banner text ("ERROR DETECTED",
  line numbers, etc.) as package names, aborting with "target not found" for
  each line of it. Verified `check_x_server_status()`'s
  `var="$(...)" || fallback` pattern is unaffected (commands on the left of
  `||` are exempted from the ERR trap per bash's documented behavior) — only
  the four `mapfile < <(...)` call sites needed a trailing `|| true` to
  neutralize the pipeline's exit status without losing real output.
- One of the corrupted runs above left the VM in a genuinely dangerous state:
  `/usr/lib/Xorg` itself got deleted (a still-running X process kept working
  only because Linux preserves an already-open file's contents after
  unlinking) — the next crash/restart/reboot would have had no X server
  binary to launch at all. Recovered by hand before any further testing.
- All fixes verified end-to-end by directly driving the VM's shell
  non-interactively rather than relying on manual re-testing: both
  `--xlibre` and `--rollback` now complete cleanly with a correct final
  `check_x_server_status()` report and no leftover `[xlibre]` pacman.conf
  entry after rollback.

### Files Modified
- `usr/local/bin/kiro-xlibre-swap` (new)
- `usr/share/man/man8/kiro-xlibre-swap.8` (new)

## 2026.06.29

### What Changed
- **Added `kiro-apps.directory`** — the freedesktop directory entry backing the new
  "Kiro Apps" application menu (Name=Kiro Apps, Icon=applications-utilities). The menu
  definition itself lives in `kiro-dot-files` (`kiro.menu`); this package ships the
  directory file the menu references, matching how the existing `kiro.directory` is
  shipped here.

- **Moved four web-link launchers out of the Internet menu into the Kiro menu** —
  `kiro-link-website`, `kiro-link-releases`, `kiro-link-discussions`, and
  `kiro-link-code` (Kiro Website / Releases / Discussions / Source Code). They carried
  `Categories=Network;X-Kiro;`, so they appeared in *both* Internet and Kiro; dropped
  `Network` → `Categories=X-Kiro;` so they now live only under the Kiro menu. (An
  earlier 115 build deleted them outright — this restores them, relocated.)

### Files Modified
- `usr/share/desktop-directories/kiro-apps.directory` (new)
- `usr/share/applications/kiro-link-website.desktop` (Categories → X-Kiro only)
- `usr/share/applications/kiro-link-releases.desktop` (Categories → X-Kiro only)
- `usr/share/applications/kiro-link-discussions.desktop` (Categories → X-Kiro only)
- `usr/share/applications/kiro-link-code.desktop` (Categories → X-Kiro only)

## 2026.06.26

### System tuning — adopt two CachyOS improvements (live diff vs clean CachyOS)

- **What Changed:** compared `kiro-system-files` against a clean CachyOS rolling install
  (`cachyos-settings`) and adopted the two genuine deltas where CachyOS was ahead. (1) Added
  `etc/modules-load.d/ntsync.conf` to autoload the `ntsync` module — NT synchronization primitives
  that significantly speed up Wine/Proton; the module ships in our default `linux-cachyos` kernel
  (and `linux-zen`) but was never loaded. (2) Fixed `etc/tmpfiles.d/thp-tuning.conf`:
  `khugepaged/max_ptes_none` was set to `511`, which is the kernel default and therefore a no-op —
  changed to `409` (split any THP >80% zero-filled) so the THP shrinker actually reduces RSS
  over-provisioning under `THP=always`, matching CachyOS.
- **Technical Details:** both tweaks are kernel-agnostic per the repo rule — `systemd-modules-load`
  silently skips `ntsync` on kernels that lack it, and `max_ptes_none=409` is valid on every 6.12+
  kernel (older kernels harmlessly fail the tmpfiles write). The wider diff confirmed Kiro is
  otherwise a superset of CachyOS (sysctl, limits, journald, systemd-oomd, ananicy-cpp all already
  ahead). Two items were left for a separate decision at the time — both now resolved in the
  follow-up below: the zram cap and the swappiness comment.
- **Files Modified:**
  - `etc/modules-load.d/ntsync.conf` (new)
  - `etc/tmpfiles.d/thp-tuning.conf`

### ZRAM sizing + swappiness comment accuracy (follow-up to the CachyOS diff)

- **What Changed:** (1) Raised the ZRAM device size from `min(ram / 2, 4096)` to `min(ram, 8192)`
  in `etc/systemd/zram-generator.conf`. The old 4 GiB cap under-served 16 GB+ machines and clashed
  with our aggressive `vm.swappiness = 150` — we told the kernel to swap eagerly but handed it a
  small target. ZRAM size is a *cap*, not a reservation (real RAM is consumed only as pages are
  actually swapped, and compressed), so a generous size is cheap; low/mid-RAM boxes now get
  ZRAM == RAM. (2) Corrected the `vm.swappiness` comment in
  `etc/sysctl.d/99-kiro-optimizations.conf`: it claimed "150 is the modern Arch ZRAM standard
  (CachyOS…)", but a clean CachyOS install actually ships `vm.swappiness = 100`. Reworded to state
  that 150 is our deliberate aggressive choice (kernel cap is 200 since 5.8), not a copied convention.
- **Technical Details:** kept an 8 GiB ceiling rather than CachyOS's unbounded `zram-size = ram`
  so very-high-RAM machines don't allocate pointless device metadata; the value change is
  kernel-agnostic. No functional change to swappiness — comment-only fix for accuracy.
- **Files Modified:**
  - `etc/systemd/zram-generator.conf`
  - `etc/sysctl.d/99-kiro-optimizations.conf`

## 2026.06.24

### kiro-report — `--copy` flag (copy the report to the clipboard)

- **What Changed:** added `-c`/`--copy` to `kiro-report`. After writing the redacted log file it now also
  copies the report to the clipboard, wrapped in a Markdown ```` ``` ```` code fence so it pastes straight
  into a Kiro Discussions code block. The support flow becomes "run → paste" instead of "open file → select
  all → copy". Inspired by MX Linux's quick-system-info-gui "Copy for forum" button, but kept as a CLI flag
  on the existing tool (kiro-report already exceeds QSI on content + PII redaction; only the one-click
  clipboard convenience was missing).
- **Technical Details:** `kiro-report` re-execs as root via `ensure_root`, so a clipboard tool run in that
  context would target root's empty session. The new `copy_to_clipboard()` helper instead harvests the
  invoking user's live session variables (`WAYLAND_DISPLAY` / `DISPLAY` / `XAUTHORITY` / `XDG_RUNTIME_DIR`)
  straight from a graphical process's `/proc/<pid>/environ` — robust against random `/tmp` `XAUTHORITY`
  paths — then runs the tool as that user with `sudo -u`. Wayland (`wl-copy`) is tried first, then X11
  (`xclip`, then `xsel`). Degrades gracefully: when no clipboard tool or graphical session is found it logs
  a warning and the file path still stands. Man page synopsis/options updated.
- **Heads-up (not yet done):** the package declares no clipboard dependency and none of
  `wl-clipboard`/`xclip`/`xsel` ship in the kiro-iso package list, so `--copy` will warn-and-skip on a stock
  install. To make it actually copy, add `wl-clipboard`/`xclip` as `optdepends` (or to the ISO package list)
  — left for Erik to decide.
- **Files Modified:** `usr/local/bin/kiro-report`, `usr/share/man/man8/kiro-report.8`

## 2026.06.21

### Remove the systemd-logind.service drop-in (`10-kiro-session.conf`)
- **What:** deleted `etc/systemd/system/systemd-logind.service.d/10-kiro-session.conf` (and its now-empty
  `.service.d` dir), plus its expected-config entries in `kiro-audit` and `kiro-verify`.
- **Why:** the drop-in overrode the deliberately-tuned upstream `systemd-logind.service` —
  `Restart=always`→`on-failure`, `RestartSec=0`→`5s`, plus `KillMode=mixed` / `KillSignal=SIGTERM`. logind
  is the seat manager that hands DRM-master to each new session, so upstream runs it `Restart=always` /
  `RestartSec=0` on purpose; weakening that is risky and the file's own comments were factually wrong
  ("Restart on failure … ensures session management works" — the opposite is true). Reverting to upstream
  behaviour is strictly safer. (It was *not* the cause of the Plasma logout black screen — that was
  `archlinux-logout` running `pkill plasma`; this is an independent correctness fix.)
- Both `kiro-audit` (`check_systemd_dropins`) and `kiro-verify` config-presence lists updated so they no
  longer expect the removed file.

### kiro-audit — new "Kiro Plasma theme/config" check
- **What:** added a `check_kiro_plasma` section that runs **only when Plasma is installed**. It reports
  two things for the installed `kiro-plasma-*` set: (1) **delivery** — the config each package ships under
  `/etc/xdg` (system-default cascade) and `/etc/skel` (new-user seed) is present and seeded; (2) **visual
  inventory** — for each element the *active* Kiro look-and-feel declares (cursor, colour scheme, icons,
  widget style, window decoration) it lists the UID 1000 user's actual effective value as **SET** (matches
  intended), **DIFFERS**, or **NOT SET** (falling back to a cascade/system default).
- **Why:** surfaces theme drift — what the look-and-feel intends vs what the session actually shows. Most
  of these only apply when the user actively selects the Global Theme, so NOT SET is a normal state, not a
  failure; the check uses `warn`, never `fail`, to avoid alarmism on a fresh install.

### Technical Details
- Reads effective values with `sudo -H -u <user> kreadconfig6` (the audit runs as root). Scoped to the
  **active** look-and-feel (`kdeglobals [KDE] LookAndFeelPackage`) so several installed theme packages
  don't each report false mismatches; a non-Kiro active look-and-feel is reported plainly.
- **Cursor is resolved through its real lookup chain** — `~/.config/kcminputrc` → `~/.icons/default/index.theme`
  → `/usr/share/icons/default/index.theme` — and reports the cursor genuinely in effect plus its source
  package, instead of just reading the (often empty) `kcminputrc` key. On a stock image this correctly
  shows the `default-cursors` value rather than `<unset>`.
- The look-and-feel `defaults` parser stores its section-header regex in a variable
  (`hdr_re='^\[([^][]+)\]...'`); the equivalent inline `[[ =~ ]]` form silently fails to match in Bash.
- Report-only — no `--fix` action for theme state. Man page `kiro-audit.8` updated with the new check.



### kiro-common — recover the invoking user on the pkexec (graphical root) path
- **Bug:** `TARGET_USER="${SUDO_USER:-$USER}"` resolved to **root** whenever a script was elevated via
  `pkexec` (the graphical password dialog from `ensure_root`). `pkexec` scrubs the environment to a
  minimal safe set — it does not set `SUDO_USER` and sets `USER=root` — so the fallback picked root.
  Any script writing or chowning user files then targeted `/root` instead of the real user's home.
- **Symptom that surfaced it:** `kiro-report` wrote its report to `/root/kiro-report-*.log` and printed a
  `file:///root/...` link the desktop user's browser cannot open (root-only directory).
- **Fix:** prefer `PKEXEC_UID` (which `pkexec` *does* export — the invoking user's uid) to recover the
  real user, then fall back to `SUDO_USER`/`USER`. The `sudo` and direct-root paths are unchanged; only
  the previously-broken pkexec path now resolves to the human who launched the command — matching what
  `sudo` already did.

### Technical Details
- `getent passwd "${PKEXEC_UID}" | cut -d: -f1` maps the uid back to a name; empty `PKEXEC_UID` (sudo /
  real-root) falls through to the original `${SUDO_USER:-$USER}`.
- Affects only `kiro-system-files` (the sole package shipping `kiro-common.sh`); the change is a strict
  correction — no consumer wants `TARGET_USER=root` under pkexec.

### kiro-common — restore /usr/local/bin on the pkexec PATH
- **Bug (same pkexec-scrub family):** `pkexec` rewrites PATH to a minimal `/usr/sbin:/usr/bin:/sbin:/bin`
  that omits `/usr/local/bin`. Scripts that call a sibling tool by bare name then fail under the graphical
  root path. `kiro-report` hit exactly this — `line 201: kiro-diag: command not found` — so every
  graphically-generated report was **missing its entire `kiro-diag` section** (hardware, GPU, kernel,
  desktop). The `sudo` path was fine because sudo's `secure_path` includes `/usr/local/bin`.
- **Fix:** `ensure_root` now passes an explicit `PATH` (with `/usr/local/sbin:/usr/local/bin` prepended)
  through the `pkexec env` re-exec, alongside the existing `TERM`. Fixes every Kiro script that shells out
  to a `/usr/local/bin` sibling, not just kiro-report.

### kiro-report — drop Qt noise + stop mis-redacting versions and C++ "::"
- The "Warnings / errors" grep surfaced Qt chatter on every install (`beginResetModel`,
  `QObject::setParent`, `QIODevice::read`, `QLayout`, ...) that never points at a real fault. Now the
  grep pipes through `grep -vF '(Qt):'` before `tail -n 40`, so the 40-line budget holds *meaningful*
  warnings (branding/partition/chwd/osprober/EFI/chcon/intel-ucode) instead of being consumed by noise.
- **Redaction false positives fixed.** The IPv4 rule matched 4-part package versions, printing
  `libva <ip>-1`, `vulkan-tools <ip>-1`, `imagemagick <ip>-1`, etc.; the IPv6 `::` rule ate every C++
  scope operator, mangling the Calamares log (`Calamares::JobThread::run` → `Calamares<ipv6>JobThr<ipv6>run`).
  - IPv4 now uses valid 0-255 octets and skips a quad followed by `-` (pkgrel) or `.<letter>` (git-version
    continuation, e.g. `sddm-git`'s `…-git` hash suffix), so versions survive while real addresses —
    including one at a sentence end (a trailing-period IP) — are still scrubbed.
  - IPv6 is anchored on non-alphanumeric boundaries, so `Word::Word` survives while real `fe80::…`,
    `::1`, and `2001:db8::…` addresses are scrubbed. PCI (`0000:03:00.0`) and timestamps (`11:32:56`)
    are untouched (no `::`). Verified across an 11-case test matrix.

### kiro-diag — reliable bootloader detection (systemd-boot / GRUB / Limine / rEFInd)
- **Bug:** detection parsed `efibootmgr` labels. A systemd-boot install reached via the removable
  fallback path (`\EFI\BOOT\BOOTX64.EFI`) is labelled only `UEFI OS` by firmware, matching none of the
  patterns → `Bootloader: unknown`. Package presence was no help either — Kiro ships `grub` + `refind`
  even when systemd-boot is what actually boots.
- **Fix:** resolve the ESP with `bootctl -p` (layout-agnostic: `/efi`, `/boot`, `/boot/efi`) and detect from
  authoritative on-disk evidence, in priority order:
  - **systemd-boot** — `bootctl is-installed` = yes, or `$ESP/EFI/systemd/systemd-bootx64.efi`, or `$ESP/loader/loader.conf`
  - **rEFInd** — `$ESP/EFI/refind/refind.conf` or `refind*.efi`
  - **Limine** — `$ESP/EFI/*/limine*.efi`, `$ESP/limine.conf`, or `/boot/limine.{conf,cfg}` (incl. BIOS)
  - **GRUB** — `$ESP/EFI/*/grub*.efi` or `/boot/grub/grub.cfg` (incl. legacy BIOS)
- Version still comes from `pacman -Q`. Verified against synthetic ESP layouts for all four loaders plus the
  no-match case; on the dev box (`UEFI OS` fallback) it now correctly reports `systemd-boot`.

### Files Modified
- `usr/local/lib/kiro-common.sh` — `TARGET_USER` honours `PKEXEC_UID`; `ensure_root` passes a PATH with `/usr/local/bin` through pkexec
- `usr/local/bin/kiro-report` — Calamares warnings exclude `(Qt):`; IPv4/IPv6 redaction tightened
- `usr/local/bin/kiro-diag` — bootloader detection rewritten to use ESP evidence, not efibootmgr labels

## 2026.06.15

### Desktop entries — localize Comment + GenericName (14 languages)
- Added translated `Comment` and a new descriptive `GenericName` to all seven shipped desktop
  entries, in 14 languages (de, fr, nl, es, it, pt_BR, pt, ru, pl, uk, zh_CN, ja, tr, cs). Brand
  `Name`s and technical `Keywords` stay English.
- The four `kiro-link-*` entries keep their URL `Comment` untouched (a URL is not translatable) and
  receive only a translated `GenericName` ("Web Bookmark").
- GenericName per entry: kiro-audit → "System Integrity Checker"; kiro-sysinfo → "System Information
  Viewer"; kiro-probe-report → "Hardware Report"; the four links → "Web Bookmark".
- **Fixed the `kiro-link-*` menu categories.** The four links had `Categories=X-Kiro;` (no registered
  main category — catch-all off-Kiro). Now `Network;X-Kiro;`: a proper Internet home everywhere, with
  `X-Kiro` still placing them in the Kiro submenu (`kiro.menu` includes them by both category and filename).
- `desktop-file-validate` now clean on all seven (the earlier `Categories` hint is resolved).

### Files Modified
- `usr/share/applications/kiro-audit.desktop`
- `usr/share/applications/kiro-sysinfo.desktop`
- `usr/share/applications/kiro-probe-report.desktop`
- `usr/share/applications/kiro-link-website.desktop`
- `usr/share/applications/kiro-link-code.desktop`
- `usr/share/applications/kiro-link-discussions.desktop`
- `usr/share/applications/kiro-link-releases.desktop`

## 2026.06.13

### kiro-audit — verify package signing (key trust + effective SigLevel)
- `check_pacman_repos` now audits the package-signing rollout: it checks the **Kiro signing key** is trusted in the pacman keyring (`149ABD0C3A0563EE`), and for `nemesis_repo`/`kiro_repo` resolves the **effective SigLevel** — per-repo override if present, otherwise the global `[options]` value (Kiro ships the repos with no per-repo SigLevel, so they inherit the global `Required DatabaseOptional`).
- Verdicts: **FAIL** if a repo enforces (`Required`/`Optional`) while the key is absent (the real footgun — pacman rejects every package, syncs break); **PASS** if enforcing + key trusted; **WARN** if still `Never` (transitional). Verified on a fresh v26.06.13 VM: PASS + PASS, 135/0/0.

### Restore template — stop reverting nemesis to unsigned
- `usr/local/share/kiro/pacman.conf` (the restore template `kiro-fix-pacman-conf` / ATT's `att-fix-pacman-conf` copy back; moved here from kiro-dot-files) still carried `[nemesis_repo] SigLevel = Never`, so a "fix pacman.conf" run silently turned signing back off. Removed the per-repo `SigLevel` from **both** `nemesis_repo` and `chaotic-aur` so they inherit the global `Required DatabaseOptional`, matching the shipped config (no per-repo overrides anywhere).

### Files Modified
- `usr/local/bin/kiro-audit`
- `usr/local/share/kiro/pacman.conf` — dropped per-repo `SigLevel` from nemesis_repo + chaotic-aur

## 2026.06.12

### Kiro onboard themes — 5 branded on-screen-keyboard themes (accessibility)

**What Changed**
- Added **5 Kiro-branded onboard themes** to ship system-wide: **Kiro Aurora** (signature dark slate, blue→green brand keys), **Kiro Daylight** (light, dark-on-white for bright rooms / low-vision light preference), **Kiro Beacon** (amber-on-black accessibility flagship — flat fills, oversized keys, sharp edges, maximum contrast), **Kiro Emerald** (green brand identity), **Kiro Azure** (blue brand identity). Onboard ships on the ISO (added to `kiro-iso-next` 2026-06-12); its stock themes look dated, so these give the on-screen keyboard a cohesive, readable, on-brand look. Names are deliberately distinct from all 17 stock onboard themes. **Default = Kiro Azure**, set system-wide via a gsettings schema override — but this only changes the *default*: a user who picks another theme in onboard's settings keeps their choice. All five remain discoverable in onboard's theme picker and in ATT's Accessibility page.

**Technical Details**
- Each theme is an onboard `.theme` (XML: `key_style`, `roundrect_radius`, `key_size`, gradients, shadow) paired with a `.colors` color scheme (XML `format="2.1"`: layered backgrounds + per-`key_group` fill/stroke/label). All designed for label↔fill contrast: white labels on the dark themes, near-black labels on Daylight's white keys, black-on-amber with white-label overrides on Beacon's dark modifier groups. All 10 files XML-validated. Delivered via **kiro-system-files** (no new package): the PKGBUILD copies the `usr/` tree wholesale, so dropping the files under `usr/share/onboard/themes/` installs them to `/usr/share/onboard/themes/` automatically — no PKGBUILD or `packages.x86_64` change needed. The default is set with a glib **gsettings override** (`usr/share/glib-2.0/schemas/zz-kiro-onboard.gschema.override`, `[org.onboard] theme=…/Kiro Azure.theme`); the `glib2` pacman hook compiles it into `gschemas.compiled` at install — no manual `glib-compile-schemas` step. Validated with `glib-compile-schemas --strict --dry-run` against onboard's real schema.

**Files Modified**
- `usr/share/onboard/themes/Kiro Aurora.theme` + `.colors`
- `usr/share/onboard/themes/Kiro Daylight.theme` + `.colors`
- `usr/share/onboard/themes/Kiro Beacon.theme` + `.colors`
- `usr/share/onboard/themes/Kiro Emerald.theme` + `.colors`
- `usr/share/onboard/themes/Kiro Azure.theme` + `.colors`
- `usr/share/glib-2.0/schemas/zz-kiro-onboard.gschema.override` *(new — default theme)*

## 2026.06.11

### `kiro-audit`: edition-agnostic desktop check (Wayland-aware)

**What Changed**
- `check_desktop()` no longer hardcodes **XFCE + ohmychadwm**. It now passes if **any** valid login session exists, scanning both `/usr/share/xsessions` and `/usr/share/wayland-sessions`. Now that KIB can build any edition (the TWMs, Budgie, …), the old checks threw four false FAILs on every non-default install — e.g. a Budgie install reported `ohmychadwm not installed` / `xfwm4 not installed` / `ohmychadwm.desktop missing` / `xfce.desktop missing` despite being perfectly healthy. Surfaced by the 2026-06-11 Budgie-ISO install test ([kiro-iso/DISTRO_TESTING.md](../../KIRO-ISO-CALAMARES/kiro-iso/DISTRO_TESTING.md)).

**Technical Details**
- Collects session names from both session dirs into an array; `pass` lists them ("desktop session(s) installed: …"), `fail` only when **none** exist (a system with no desktop is the real fault). Added Wayland session coverage — the first Wayland edition (Budgie) would otherwise be invisible to the audit. Kept the `edu-chadwm` dropped-package check (edition-agnostic). Verified against the Budgie test install (sessions found: `qtile`, `budgie-desktop`, `labwc`, `qtile-wayland`) → PASS, replacing the 4 false FAILs.

**Files Modified**
- `usr/local/bin/kiro-audit`

### `kiro-audit`: live-ISO guard (`--force` to override)

**What Changed**
- Running `kiro-audit` in the **live ISO** produced a wall of irrelevant FAILs (read-only squashfs root, archiso packages/config present — most installed-system checks don't apply). It now detects the live ISO (`/run/archiso`) and exits early with a clear banner, **before** the root prompt. `--force` runs it anyway for dev inspection. Verified on the live Budgie ISO: bare run → banner + exit; `--force` → full run.

### `kiro-audit`: cachyos-enabled is a PASS, not a WARN

**What Changed**
- An enabled `[cachyos]` repo no longer WARNs — it's a legitimate state: chwd drivers during install, and going forward `cachyos niri` / `cachyos hyprland` packages (ship the ISO, users do the rest). The keyring + mirrorlist FAIL checks for an *enabled* block stay (without them pacman syncs break).

### `kiro-audit`: MAKEFLAGS accepts Kiro's deliberate `nproc-1`/`nproc-2`

**What Changed**
- `MAKEFLAGS=-jN` a couple below the CPU count no longer WARNs — the Kiro flow scripts deliberately leave 1–2 CPUs free for headroom. PASS when N is in `[nproc-2 .. nproc]` (e.g. `-j14` on a 16-CPU box); WARN only outside that band; FAIL if unset.

## 2026.06.08

### `kiro-audit`: verify GRUB boot-safety hooks in `check_bootloader()`

**What Changed**
- `check_bootloader()` now audits the new `kiro-bootloader-grub` boot-safety hooks: on systems where **GRUB is the live bootloader** it confirms `/usr/bin/kiro-grub-install` + the pacman hook are installed. It deliberately does **not** flag grub being installed on a systemd-boot system — ISO builders legitimately need the `grub` package (archiso optdepend), so grub presence there is normal, not a cleanup failure.

**Technical Details**
- Keys on the **live bootloader** (`/boot/efi/loader/loader.conf` for systemd-boot, `/boot/grub/grub.cfg` for GRUB), not on the `grub` package — `grub` is part of archiso so it is always installed and proves nothing.
- Pre-promotion safe: when GRUB is in use but the boot-safety package isn't shipped yet, the check stays silent (no FAIL/WARN), preserving the clean audit baseline. Name-agnostic for `kiro-bootloader-grub` and `kiro-bootloader-grub-nemesis`.
- Mirrors what was verified live on VirtualBox (BIOS + UEFI) and on bare metal (worf) for the `kiro-bootloader-grub-nemesis` rollout.

**Files Modified**
- `usr/local/bin/kiro-audit` — boot-safety block appended to `check_bootloader()`.

## 2026.06.06

### `99-kiro-optimizations.conf`: refresh stale lqx scheduler comments (kernel-agnostic, accurate)

**What Changed**
- The commented-out `kernel.sched_*` knobs and the RCU stall timeout in `etc/sysctl.d/99-kiro-optimizations.conf` still carried "Not supported on lqx 7.x kernel" / "Not supported on this kernel" notes. Kiro dropped lqx for `linux-cachyos` (default) + `linux-zen` (fallback) on 2026-05-28, so the comments were stale. Investigated each knob on the live `linux-cachyos 7.0.11` kernel and rewrote the comments to state the real, kernel-agnostic reason each stays disabled.
- **Net result: nothing was uncommented.** The TODO's hypothesis ("uncomment what cachyos supports") inverted on inspection — every knob either no longer exists as a sysctl on any modern kernel, or is already at its kernel default, so enabling it would be wrong or a no-op.

**Technical Details**
- `sched_latency_ns` / `sched_min_granularity_ns` / `sched_wakeup_granularity_ns`: removed kernel-wide in 6.6 when EEVDF replaced CFS — absent in both sysctl and debugfs on cachyos/zen/lts/hardened/mainline. EEVDF's nearest equivalent (`base_slice_ns`) is debugfs-only. Comment now documents this; kept commented.
- `sched_migration_cost_ns` (Optional section): not a sysctl since 5.13 — moved to `/sys/kernel/debug/sched/migration_cost_ns`. Documented as debugfs-only.
- `sched_autogroup_enabled`: confirmed **present** on cachyos (`CONFIG_SCHED_AUTOGROUP=y`, value 1). Left commented at the kernel default (enabled) on purpose — disabling only helps dedicated audio/RT boxes; per community-first defaults we keep the better general default and let audio users opt in.
- `sched_rt_runtime_us` / `sched_rt_period_us`: confirmed **present** and already at the exact wanted values (950000 / 1000000 = kernel defaults); `CONFIG_RT_GROUP_SCHED` is off on cachyos. Setting them is a no-op; kept commented.
- `rcu_cpu_stall_timeout`: it is the `rcupdate` module parameter (set via cmdline / `/sys/module/rcupdate/parameters/`), never a sysctl. Comment corrected.
- Also generalised one unrelated stale lqx mention: the active `kernel.unprivileged_userns_clone` comment now cites `linux-hardened` instead of lqx as the kernel that defaults it to 0.
- Verified empirically with `/proc/sys/kernel/`, `/proc/config.gz`, and `sudo ls /sys/kernel/debug/sched/`. No active settings changed — comments only.

**Files Modified**
- `etc/sysctl.d/99-kiro-optimizations.conf`

## 2026.06.04

### `kiro-audit`: verify `kiro-calamares-tweak-tool` removal (Calamares cleanup)

**What Changed**
- Added a check to the "Calamares cleanup" section confirming `kiro-calamares-tweak-tool` is removed post-install. It is an install-time-only tool; if not stripped during Calamares it leaks onto the user's installed system. The removal itself was fixed separately (added to the Calamares removal list, 2026-06-04); this is the verification hook so a regression can't pass silently — per the "testcase what we create" rule.

**Technical Details**
- One line next to the existing `calamares` / `mkinitcpio-archiso` / `memtest86+` checks: `pkg_missing kiro-calamares-tweak-tool` → `fail` on presence (a real leak, not a warn).

**Files Modified**
- `usr/local/bin/kiro-audit`

### `kiro-audit`: fix stale `ohmychadwm-git` package name (false FAIL)

**What Changed**
- `kiro-audit` checked for the package `ohmychadwm-git`, but Phase 2 of the Kiro package-naming work dropped the `-git` suffix — the installed package is now `ohmychadwm`. Every installed system (verified on metal boxes picard + riker against ISO `v26.06.04`) reported a spurious `FAIL ohmychadwm-git not installed` even though the WM, binary, and session file are all present. Renamed the check to `ohmychadwm` so the audit reports 0 FAIL on a correct install — important ahead of the betatester ISO, since the audit ships in the image.

**Technical Details**
- Three references updated: the desktop check (`check_desktop`), the `pacman -Qk` integrity exclude (`ohmychadwm` legitimately reports expected missing files as a local `/usr/local/bin` install), and the man page synopsis.
- Swept the script and repo for other stale `-git` package names — this was the only one.
- Also corrected a stale man-page line that claimed the audit checks for `multilib` in pacman.conf — multilib has been off by default since 2026-05-28 and that check was already removed from the script. Man page now reflects the real repo checks (nemesis_repo + chaotic-aur present, cachyos commented out).

**Files Modified**
- `usr/local/bin/kiro-audit`
- `usr/share/man/man8/kiro-audit.8`

### `kiro-audit`: btrfs snapshot verification hook

**What Changed**
- Added a `check_btrfs_snapshots` section to `usr/local/bin/kiro-audit` — the verification hook for the opt-in btrfs snapshot stack that ATT's Btrfs page installs. It confirms the Kiro layout and policy actually landed on a btrfs box, per the "testcase what we create" rule.
- Behaviour is opt-in-aware so it never produces false failures: a non-btrfs root (incl. the live ISO) passes-and-returns ("not applicable"); a btrfs root with no snapshot stack passes-and-returns ("opt-in via ATT, expected default"). Only once the user has opted in does it verify the full configuration.
- When set up, it checks: the four-package Garuda stack (`snapper`, `snap-pac`, `btrfs-assistant`, `btrfsmaintenance`); the snapper `root` config; `TIMELINE_CREATE=no` (Kiro policy — no hourly timeline); `snapper-cleanup.timer` enabled; `snapper-timeline.timer` NOT enabled; and `btrfsmaintenance-refresh.path` (warn-only). It also checks the ISO-side `@snapshots → /.snapshots` subvolume that Calamares pre-stages.

**Technical Details**
- Mirrors the policy in `~/btrfs.md` and the exact setup sequence ATT runs (`launch_btrfs_setup_in_terminal`), so the audit and the installer agree.
- `--fix` remediations added for the three safe, idempotent policy items: set `TIMELINE_CREATE=no`, enable `snapper-cleanup.timer`, disable `snapper-timeline.timer`. Package install and `create-config` are deliberately left to ATT's interactive flow (not auto-fixed).
- Root fstype and the `TIMELINE_CREATE` parse are guarded with `|| echo ""` / `|| true` so a missing line can't trip the `set -euo pipefail` ERR trap. `findmnt` is used for fstype + the `/.snapshots` mount check (util-linux, always present); all checks are kernel-agnostic. `bash -n` passes; full run needs a btrfs root + root (Erik to verify post-build).

**Files Modified**
- `usr/local/bin/kiro-audit`

### `kiro-audit`: disk format & LUKS encryption verification hook

**What Changed**
- Added a `check_disk_format` section to `usr/local/bin/kiro-audit` — the verification hook for the partitioning/filesystem choice now offered in Calamares (ext4 or btrfs root, optional full-disk LUKS, optional encrypted swap). Reports the chosen layout as INFO and, when LUKS is in use, asserts the encryption is sound. Closes the gap where nothing in the toolchain confirmed an encrypted install was correctly set up.
- Conditional/no-false-failure by design: an unencrypted install (the default, and the live ISO) prints one INFO line + a single pass ("no LUKS containers — expected default") and returns. Only when `crypto_LUKS` devices are actually present does it run the encryption asserts.
- When encrypted, it checks: each LUKS container is **LUKS2** (warn on legacy LUKS1/PBKDF2); the initramfs carries a `sd-encrypt`/`encrypt` unlock hook (else a future `mkinitcpio` rebuild would lock the box out); `/crypto_keyfile.bin` is `600 root:root` (fail + `--fix chmod 600` if loose); and at least one active dm-crypt mapping exists. INFO lines report root fstype/source, container list, and per-container cipher.

**Technical Details**
- Detection is `lsblk -rpno NAME,FSTYPE | awk '$2=="crypto_LUKS"'`; LUKS version/cipher via `cryptsetup luksDump`. dm-crypt liveness counts the tab-bearing `dmsetup ls --target crypt` lines (skips the "No devices found" string). Kernel-agnostic and util-linux/cryptsetup only.
- Verified live against all three production-ISO VMs (2026-06-04): unencrypted ext4 → +1 pass; LUKS-ext4 → +5 pass; LUKS-btrfs (2 containers incl. encrypted swap) → +7 pass; all 0 WARN / 0 FAIL. `bash -n` passes. `/kiro-syscheck` already invokes `kiro-audit`, so its summary now carries the encryption asserts with no separate change needed.

**Files Modified**
- `usr/local/bin/kiro-audit`

### `kiro-report`: disk encryption hint

**What Changed**
- Added a `section_encryption` block to `usr/local/bin/kiro-report` so a help report states the partitioning/encryption choice up front — the first thing a maintainer needs on any boot/unlock/install issue. Mirrors the new `kiro-audit` `check_disk_format` (the two tools now agree on how encryption is reported).
- Three fields: root filesystem (ext4/btrfs), encryption (`none` or `LUKS2 full-disk (N container(s))`), and encrypted swap (yes/no). Unencrypted installs print `none` and nothing else.

**Technical Details**
- kiro-report already runs as root, so the LUKS version comes straight from `cryptsetup luksDump`; no device UUIDs are printed and the output flows through the existing `redact()` (the `luks-<uuid>` mapper names would be scrubbed regardless — verified 0 raw UUIDs in the generated reports).
- Encrypted-swap detection uses `lsblk -rno FSTYPE,TYPE` matching a `swap`+`crypt` row, **not** `swapon` — the active encrypted swap surfaces as `/dev/dm-N`, which hides the crypt layer. Verified live on all three production-ISO VMs: unencrypted → `none`; LUKS-ext4 → LUKS2, swap no; LUKS-btrfs → LUKS2 (2 containers), swap yes.

**Files Modified**
- `usr/local/bin/kiro-report`

## 2026.06.01

### New tool: `kiro-report` — one public-safe diagnostic file for Kiro Discussions

**What Changed**
- Added `usr/local/bin/kiro-report`, which produces a single log file a user can paste into the Kiro Discussions board when asking for help. It bundles the full `kiro-diag` snapshot **plus** the dynamic failure evidence a maintainer actually needs to debug — then redacts every system-identifying value so it is safe to post on a public board. `kiro-diag` itself is left untouched (it stays the live, colored, on-screen tool referenced in ATT).
- Report contents: the complete `kiro-diag` snapshot; **graphics driver packages** with versions (Xorg `xf86-video-*`/`xf86-input-*`, Mesa, Vulkan, VA-API/VDPAU, NVIDIA); the **full list of explicitly-installed packages** (`pacman -Qe`); **failed systemd units**; **this-boot journal errors** (priority err+); **kernel ring-buffer errors** (`dmesg`); **recent pacman transactions**; and the **Calamares install log** (`/var/log/Calamares.log`) when present.
- Redaction replaces IPv4/IPv6 addresses, MAC addresses, UUIDs, the systemd machine-id, the hostname, and the username (incl. `/home/<user>`) with placeholders. The file footer reminds the user to skim it once before posting.
- Flags: `--help` / `--version` / `--output PATH`. Default output `~/kiro-report-YYYYMMDD-HHMMSS.log` (timestamped, never overwrites), chowned back to the invoking user. Ships a man page `usr/share/man/man8/kiro-report.8`; added a `kiro-report(8)` cross-reference to `kiro-diag.8`.

**Technical Details**
- Reuses `kiro-diag` by invoking it inside a colors-blanked subshell and piping through a single `redact()` `sed -E` filter, so the section logic stays in one place (DRY) rather than duplicated. The subshell blanks the color vars and `redact()` also strips any residual ANSI, so the file is always plain text even though the parent's stdout is a TTY.
- Redaction order matters: MAC and dashed-UUID rules run before the broader machine-id (`\b[0-9a-f]{32}\b`) and IPv6 (`::`-anchored) rules. The IPv6 rule only fires on the `::` double-colon, so **PCI addresses** (`0000:03:00.0`) survive intact — verified on the dev box that IP/IPv6/machine-id (both the `initrd=` path and `systemd.machine_id=`)/root-UUID/hostname/username are all stripped while PCI IDs, timestamps and Calamares warnings are preserved. Per the agreed privacy line, the partition UUID is redacted but the timezone is kept (coarse, useful for mirror/time-sync issues).
- All log pulls are guarded with `|| true` so `set -Euo pipefail` + the kiro-common ERR trap don't fire on empty `grep`/`journalctl` results. No PKGBUILD change — the package `cp -a`'s `usr/` wholesale, so the new script + man page are picked up automatically. `bash -n` and `--help` verified; full run needs root (Erik to verify post-build with `sudo kiro-report`).
- Related: complements the existing `kiro-calamares-log` (Calamares-only summary); `kiro-report` is the all-in-one bundle.

### New tools: `kiro-set-cores-min1` / `kiro-set-cores-min2` — leave 1–2 cores free for makepkg

**What Changed**
- Added `usr/local/bin/kiro-set-cores-min1` and `kiro-set-cores-min2`, companions to `kiro-set-cores`. Where `kiro-set-cores` sets `MAKEFLAGS=-jN` to *all* cores, these set it to `N-1` and `N-2` respectively (8 cores → `-j7` / `-j6`), leaving 1 or 2 cores free so the desktop stays responsive during long AUR builds. Both also flip `PKGEXT` to `.pkg.tar.zst` like the original.
- Each ships the standard `--help` / `--version` / `--dry-run` flags and a man page (`kiro-set-cores-min1.8`, `kiro-set-cores-min2.8`). Added to the README command table. These back the ATT full-package menu entries and run standalone from the terminal.

**Technical Details**
- Cores read via `nproc`; target = `nproc - RESERVE` (RESERVE=1/2), floored to `-j1` with a warn on low-core boxes.
- The sed is broadened from the original's narrow `#MAKEFLAGS="-j2"` match to `s/^#?MAKEFLAGS=.*/MAKEFLAGS="-jN"/` (with `-E`), so it works whether the line is the commented default or already set by a prior `kiro-set-cores` run, and is idempotent. Verified the `#-- Make Flags:` documentation comment is left untouched (only the `#MAKEFLAGS=` line carries `MAKEFLAGS=`).
- Both scripts source `kiro-common.sh` like the rest of the suite; verified `bash -n`, `--help`, and `--dry-run` on the dev box (16 cores → `-j15` / `-j14`). No PKGBUILD change — the package `cp -a`'s `usr/` wholesale.

### New tool: `kiro-calamares-log` — summarise the Calamares installer log

**What Changed**
- Added `usr/local/bin/kiro-calamares-log`, a companion to `kiro-audit`. It reads `/var/log/Calamares.log` and prints a short readable summary instead of the ~1600-line raw dump: header (version, branding, target disk, user, host), the install job **timeline with per-job duration** (Kiro modules marked `*`), real **WARNINGs** (benign Qt/chcon/EFI-probe/branding noise filtered), **ERRORs/tracebacks**, and a one-line **CLEAN / FAILED verdict**.
- Switches: `--full` (append raw log), `--scrub` (redact host/user/IP), `--save [FILE]` (write colour-free plain text), `--upload` (post the scrubbed summary to a paste host and print the URL — implies `--scrub`). Plus the standard `--help` / `--version`.
- Ships a man page `usr/share/man/man8/kiro-calamares-log.8` and is listed in the README command table.

**Technical Details**
- Parses only the **last** `=== START CALAMARES` session (the log accumulates across launches). Completion is detected by Calamares reaching its final job ("Saving files for later"), so the normal 42/43 job count is correctly read as CLEAN (job 43 is Calamares' internal finalize), not "incomplete".
- Per-job duration = gap to the next job's timestamp; the last job is bounded by the final log timestamp.
- Warning filter keeps only `[2]` lines carrying an actual `WARNING` token (drops the bare C++ function-signature context lines), then removes a known-benign set. `--scrub` anchors the IP regex with word boundaries so it doesn't clip the dotted Calamares version string.
- Log is world-readable, so no root needed. Verified end-to-end on a real VM install (VERDICT: INSTALL CLEAN, 0 errors). No PKGBUILD change — the package `cp -a`'s `usr/` wholesale.

### kiro-calamares-log: `--upload` paste host switched from 0x0.st to paste.c-net.org

**What Changed**
- The `--upload` target moved from `https://0x0.st` to `https://paste.c-net.org`. 0x0.st is blanket-blocked as a malware/abuse-hosting domain by mainstream threat-intel blocklists — confirmed in the field that ISP filters (Telenet Safesurf/Safespot, powered by SAM Seamless Network), Proximus's filter, and Bitdefender all block it independently — so `--upload` failed for most users regardless of their network, not because of a script bug.
- `--upload` failures now print curl's actual error (e.g. connection reset, block page) instead of a blank "failed", so a future host-level block is diagnosable.

**Technical Details**
- paste.c-net.org takes a **raw POST body** and returns the paste URL directly, so the call changed from multipart `curl -F'file=@-;filename=...'` to `curl --data-binary @- "${PASTE_SERVICE}/"`.
- Replaced the `2>/dev/null` on the upload curl with a temp file capturing stderr, surfaced in the failure message. Verified the new host round-trips (upload → fetch back byte-for-byte) and is not DNS-hijacked. `--save` remains the always-reliable fallback since *any* anonymous paste host can eventually be category-flagged.

### kiro-audit: microcode check is now VM-aware

**What Changed**
- `check_microcode` no longer reports `FAIL  No microcode image found in /boot` on a virtual machine. A VM has no real CPU to update, so there is legitimately no `intel-ucode.img` / `amd-ucode.img` in `/boot` — flagging it as a failure produced a false negative on every VirtualBox/QEMU audit. On a VM it now reports `PASS  No microcode image in /boot — expected, this is a virtual machine (not real metal)`. On bare metal a missing image is still a real `FAIL`.

**Technical Details**
- Added a `systemd-detect-virt --vm --quiet` branch between the AMD `elif` and the final `fail`. The function detects the VM itself (the `is_vm` flag in `main()` is a local, not visible inside `check_microcode`).
- Verified `bash -n` clean; the dev box (bare metal) correctly keeps the FAIL path.

**Files Modified**
- `usr/local/bin/kiro-audit`

## 2026.05.31

### Split `kiro-skell` into a fast default + `kiro-skell-all` full-backup variant

**What Changed**
- The old `kiro-skell` (which backed up the **whole** `~/.config` before copying `/etc/skel`) was renamed to **`kiro-skell-all`** — behavior unchanged.
- A new, faster **`kiro-skell`** is now the default: it backs up **only** the `~/.config` entries that `/etc/skel/.config` will overwrite, then copies all of `/etc/skel` as before. Full `~/.config` backups had become slow as caches grew (multi-GB); the only data at risk is what gets overwritten, so that is all the new default backs up.
- The `/etc/skel` copy step is identical in both (overwrite all).

**Technical Details**
- New `kiro-skell` scans `/etc/skel/.config/*` at runtime and backs up each matching `~/.config/<name>` into `~/.config-backup-<stamp>/.config/`. Dynamic scan (not a hardcoded list) so it auto-adapts per ISO and never drifts stale.
- Both scripts stay self-contained (inline helpers, no `kiro-common.sh`) so ATT's `skell` keeps fetching `kiro-skell` verbatim — `skell` now tracks the fast variant on the next `fetch-configs.sh` run.
- Man pages: new `kiro-skell-all.8`; `kiro-skell.8` rewritten for the scoped behavior; both cross-reference via `SEE ALSO`. Fixed the stale `FILES` line that listed `kiro-common.sh` as a dependency.
- No PKGBUILD change needed — the package `cp -a`'s `usr/` wholesale, so the renamed + new files ship automatically.
- Verified: `bash -n` clean on both; `--dry-run` on each prints the expected backup scope.

**Files Modified**
- `usr/local/bin/kiro-skell` (new, fast) and `usr/local/bin/kiro-skell-all` (renamed from `kiro-skell`)
- `usr/share/man/man8/kiro-skell.8` (rewritten), `usr/share/man/man8/kiro-skell-all.8` (new)
- `README.md`, `CLAUDE.md`

### `kiro-skell` made self-contained — single source of truth for ATT's `skell`

**What Changed**
- `kiro-skell` no longer sources `/usr/local/lib/kiro-common.sh`; it inlines the helpers it uses (colors, `log_info`, `log_success`, `show_help`, `show_version`, `execute_or_dryrun`, ERR trap). It now runs unchanged on any distro. This makes it the **single source of truth** for ATT's `skell` (cross-distro, where `kiro-common.sh` does not exist) — ATT fetches this file verbatim and ships it as `usr/bin/skell`. The copy direction is one-way: ATT pulls from here; this repo stays unaware of ATT.
- The intro block is now colored (`log_section` + body) instead of a plain `echo` banner, and the whole script names itself via `"$(basename "$0")"`, so the same bytes print `kiro-skell` here and `skell` when ATT ships it — no rewriting on copy.

**Technical Details**
- Documented exception added to `CLAUDE.md` (Shared library section): `kiro-skell` is the one script that does not source `kiro-common.sh`; keep the inline helpers in step with the library by hand if its log format changes.
- Verified: `bash -n` clean; `--help`, `--version`, `--dry-run` all work standalone (no library present); run under the name `skell` it prints `skell`.

**Files Modified**
- `usr/local/bin/kiro-skell`
- `CLAUDE.md`

### Renamed `kiro-skel` → `kiro-skell` (single-L → double-L) for naming consistency

**What Changed**
- The skel-restore command is now consistently spelled with two L's. The shipped binary was already `usr/local/bin/kiro-skell`, but its man page and README still called it `kiro-skel`; that mismatch is now closed. The double-L `kiro-skell` (Kiro) / `skell` (ATT) spelling is the canonical convention, recorded in `Kiro-HQ/ASSISTANT.md`.

**Technical Details**
- `/etc/skel` (the Linux skeleton path) is untouched — only the *command name* changed. The rename never touches filesystem paths.
- Man page `usr/share/man/man8/kiro-skel.8` renamed to `kiro-skell.8` (via `git mv`); `.TH KIRO-SKEL` → `.TH KIRO-SKELL`, date bumped to 2026-05-31, all in-body `kiro-skel` references updated.
- `README.md` tool table: `kiro-skel` → `kiro-skell`.
- `usr/local/bin/kiro-skell` help/intro text referred to the command as bare `skel` ("run skel in a terminal") — updated to `kiro-skell` so it names a command that actually exists.

**Files Modified**
- `usr/share/man/man8/kiro-skell.8` (renamed from `kiro-skel.8` + content)
- `README.md`
- `usr/local/bin/kiro-skell`

### `kiro-probe` offline save + `kiro-probe-report` HTML insight page

**What Changed**
- `kiro-probe` gains `-s`/`--save [DIR]`: instead of uploading to linux-hardware.org, it saves the probe locally (`hw.info` directory + `hw.info.txz`) and generates a readable HTML insight report from it. This is the offline path — useful when the upload server is down (as happened) or when you just want the data as one local file. Default upload behaviour is unchanged when `--save` is absent.
- New `kiro-probe-report` command turns any saved probe (an `hw.info.txz` archive or `hw.info` directory) into a single self-contained, colour-coded HTML page: system summary cards, a device-status overview (works / detected / failed), a grouped device table, and collapsible raw-log sections (inxi, lscpu, dmidecode, lsblk, smartctl, sensors, glxinfo, lspci, lsusb, nmcli, systemd-analyze, dmesg). Runs without root and contacts no server.

**Technical Details**
- New `usr/local/lib/kiro-probe-report.py` — the HTML generator (the repo's first Python file). Parses the probe's `host` (key:value) and `devices` (`;`-delimited, with a per-device status field) plus selected `logs/`, and emits one dependency-free HTML file with inline CSS. Status colour-codes green/blue/red. Kept as a silent helper invoked by a bash wrapper, so the user-facing layer still sources `kiro-common.sh` per repo convention. `ruff` clean.
- New `usr/local/bin/kiro-probe-report` — bash wrapper (sources `kiro-common.sh`, `--help`/`--version`/`--dry-run`). Resolves a `.txz` (extracted to a temp dir cleaned by an EXIT trap) or a directory to the dir holding `host`, then calls the generator. `chown`s the output back to `$SUDO_USER` when run under sudo.
- Two bugs found and fixed in the wrapper during testing: (1) `resolve_info_dir` originally returned its path via command substitution, so the `WORKDIR` it set lived only in the subshell — the temp dir leaked and parent `WORKDIR` stayed empty. Rewritten to set a global `INFO_DIR` (no subshell). (2) The `cleanup` EXIT-trap function ended on a short-circuited `[[ ... ]] && rm`, returning non-zero when there was nothing to clean; under `set -Euo pipefail` that tripped `kiro-common.sh`'s ERR trap and printed a spurious "ERROR DETECTED" banner (with a misleading stale `BASH_COMMAND`). Added an explicit `return 0`.
- The HTML carries a prominent local-only privacy banner: the raw-log sections embed hardware serial numbers (dmidecode/smartctl/lsblk), so the file is marked do-not-publish.
- New man page `kiro-probe-report.8`; `kiro-probe.8` updated for `--save`. Both lint clean (`groff -man -z`). Verified end-to-end against a real saved probe: both `.txz` and directory inputs render identically (132 KB), bad input exits 1, no temp-dir leak, no spurious ERR banner.

**Files Modified**
- `usr/local/bin/kiro-probe` (added `--save`)
- `usr/local/bin/kiro-probe-report` (new)
- `usr/local/lib/kiro-probe-report.py` (new)
- `usr/share/man/man8/kiro-probe-report.8` (new)
- `usr/share/man/man8/kiro-probe.8` (updated)

### `kiro-audit` — detect virtual machine and close with an anti-panic note

**What Changed**
- `kiro-audit` now detects when it runs inside a virtual machine and ends its output with a clear sentence explaining that the audit is intended for real (bare-metal) hardware, so the expected live-ISO/VM failures (memtest86+ missing files, live-only cleanup checks, etc. — ~22 FAILs on the live ISO) don't read as a broken install. All checks still run; nothing is skipped.
- The run header also gains a `Virt :` line naming the hypervisor (e.g. `oracle` for VirtualBox) when one is detected.

**Technical Details**
- Detection via `systemd-detect-virt --vm --quiet` in `main()` (local `is_vm`/`vm_type`); `|| true` guards the type lookup against the ERR trap. No new dependency — `systemd-detect-virt` ships with systemd.
- The closing banner is emitted as the last output, after the PASS/WARN/FAIL summary and the normal completion banner, so it stays visible even when `exit 1` fires on failures. The summary tail was refactored to compute a local `rc` and `exit "${rc}"` once at the end instead of an inline `exit 1`. `bash -n` clean.
- The closing message is hand-wrapped into short lines (longest ~62 cols) so it fits inside the 76-col banner and the alacritty terminal without wrapping mid-word.
- Verified live on the VirtualBox live-ISO VM (`liveuser`): `systemd-detect-virt` → `oracle`, banner prints after the 22-failure summary.

### Settings Manager entries — Kiro System Audit + System Information (inxi)

**What Changed**
- Two new XFCE Settings Manager launchers so Kiro's system tools are reachable from the graphical Settings dialog, not just the terminal:
  - **Kiro System Audit** → runs `kiro-audit` (Kiro K icon).
  - **System Information** → runs a complete `inxi -Fxxxz` report (familiar from ArcoLinux).
- Both open in **alacritty** (the terminal common to every Kiro environment, not only XFCE) and stay open with a `Press Enter to close...` prompt so the output is readable.

**Technical Details**
- New files `usr/share/applications/kiro-audit.desktop` and `usr/share/applications/kiro-sysinfo.desktop`. Category line `System;Settings;X-XFCE-SettingsDialog;X-XFCE-SystemSettings;` — `X-XFCE-SettingsDialog` is what surfaces them in the Settings Manager, `X-XFCE-SystemSettings` groups them under **System** (without it they land in *Other*).
- Exec uses `alacritty -e bash -c "<cmd>; echo; read -rp 'Press Enter to close...'"` instead of relying on the XFCE terminal helper (`exo-open`): on the live ISO that helper is set to an undefined `custom-TerminalEmulator`, so `Terminal=true` launchers silently fail. Explicit alacritty sidesteps it and works across DEs.
- `inxi -Fxxxz`: `-F` full report, `-xxx` maximum extra data, `-z` filters MAC/IP/identifying data. `inxi` already ships in `archiso/packages.x86_64`.
- Both add `TryExec=` (`kiro-audit` / `inxi`) so the entry auto-hides if the tool is removed.
- Both files pass `desktop-file-validate`; verified live in the Settings Manager under System.

### Settings Manager — surface 5 stock system tools in the System overview

**What Changed**
- Five standard tools that previously lived only in the app menu now also appear in the System group of the Settings Manager, so users get a single "what can I change / what's installed" overview (a deliberate feel-of-control selling point carried over from ArcoLinux). They remain in the app menu exactly as before — these entries are additive, not replacements:
  - **Firewall** (`firewall-config`) — Kiro ships firewalld default-on, so a firewall GUI in System Settings is the most natural fit.
  - **Timeshift** (`timeshift-launcher`) — backups / system restore.
  - **Disks** (`gnome-disks`) — drive / partition / SMART management.
  - **Advanced Network Configuration** (`nm-connection-editor`).
  - **Disk Usage Analyzer** (`baobab`).
- GParted was intentionally left menu-only (destructive root tool — avoid accidental clicks). hardinfo2 left out too (the inxi entry covers system info).

**Technical Details**
- Implemented as same-desktop-ID override copies shipped to `usr/local/share/applications/` (higher XDG_DATA_DIRS precedence than `/usr/share/applications`), so the menu entry stays identical — no duplicate icon — and gains the settings categories. Full upstream files copied verbatim to preserve translations.
- **Two categories are required**, not one: `xfce4-settings-manager` only shows an entry that has **both** the freedesktop `Settings` main category **and** `X-XFCE-SettingsDialog`. `X-XFCE-SettingsDialog` alone is insufficient — this is why Timeshift (`System;` only) and Disks (`...Utility...`) initially did not appear until `Settings;` was added. `X-XFCE-SystemSettings` places them in the **System** group.
- Every override carries `TryExec=<binary>` so that if the user removes the underlying app, the Settings Manager auto-hides the now-dead entry (the shipped `.desktop` is owned by edu-system-files, not the app's package, so it would otherwise persist as a broken icon).
- All five pass `desktop-file-validate`; verified deployed live on the VM.

**Files Modified**
- `usr/local/bin/kiro-audit`
- `usr/share/applications/kiro-audit.desktop` (new)
- `usr/share/applications/kiro-sysinfo.desktop` (new)
- `usr/local/share/applications/firewall-config.desktop` (new)
- `usr/local/share/applications/timeshift-gtk.desktop` (new)
- `usr/local/share/applications/org.gnome.DiskUtility.desktop` (new)
- `usr/local/share/applications/nm-connection-editor.desktop` (new)
- `usr/local/share/applications/org.gnome.baobab.desktop` (new)

## 2026.05.29

### `kiro-audit` — verify cachyos keyring/mirrorlist when `[cachyos]` is active

**What Changed**
- `check_pacman_repos` now goes further when it finds `[cachyos]` uncommented in `pacman.conf`: it confirms `cachyos-keyring` is installed and `/etc/pacman.d/cachyos-mirrorlist` exists. An active cachyos repo without those breaks every pacman sync (signature rejection / missing `Include=` target). This is the verification hook for the new ATT Pacman-page CachyOS toggle, which bootstraps both (bundled packages + `setup-cachyos`, mirroring Chaotic-AUR) before enabling the repo.

**Technical Details**
- Two new checks inside the existing `if grep -q '^\[cachyos\]'` branch: `pkg_installed cachyos-keyring` → PASS/FAIL, and `[[ -f /etc/pacman.d/cachyos-mirrorlist ]]` → PASS/FAIL. The commented-out and absent branches are unchanged (still PASS/WARN — Kiro ships it commented, opt-in). No new `main()` entry; folded into `check_pacman_repos`. `bash -n` clean.

### `kiro-audit` — new `check_chwd` surfaces the Calamares chwd-skip marker

**What Changed**
- New audit section warns when `/var/log/kiro-chwd-skipped.log` exists on the installed system. That marker is written by the Calamares chwd module when `chwd --autoconfigure` could not install the detected driver profile (e.g. a profile package missing from the configured repos), in which case the install now completes on the open driver instead of aborting. Without this check the fallback would be silent — the user would have a working but driver-less system and no signal as to why. Paired with the non-fatal chwd change in [kiro-calamares-config](/home/erik/KIRO/kiro-calamares-config/CHANGELOG.md): that change keeps the install alive, this check makes the skip visible.

**Technical Details**
- WARN (not FAIL): a skipped profile means the system is usable on nouveau/mesa, not broken. The marker body (reason + retry hint) is echoed indented under the WARN line. When no marker exists → PASS (covers both "autoconfigure succeeded" and `driver=free`).
- Section title `chwd driver install`. Called between `check_nvidia` and `check_bootloader` in `main()`. Kernel-agnostic (no kernel-specific paths).
- `bash -n` clean.

**Files Modified**
- `usr/local/bin/kiro-audit`

### `kiro-audit` — `check_pacman_repos` now checks the cachyos opt-in state

**What Changed**
- `check_pacman_repos` gained a cachyos row. Kiro now ships `[cachyos]` commented out in the installed `/etc/pacman.conf` (kiro_final disables it after install — see [kiro-calamares-config](/home/erik/KIRO/kiro-calamares-config/CHANGELOG.md)). The audit reports: PASS when `[cachyos]` is commented (opt-in, as shipped); a soft WARN if it is active (legitimate only if the user re-enabled it on purpose) or absent entirely.

**Technical Details**
- Soft WARN rather than FAIL on an active repo: re-enabling cachyos is a valid user choice, so it must not read as a defect. Matches the existing "intended-state, advisory" tone of the repo checks.
- chaotic-aur remains a FAIL-if-missing check: it is the update source that backs `linux-cachyos` once cachyos is off, so its absence is a real defect.

**Files Modified**
- `usr/local/bin/kiro-audit`

---

## 2026.05.28

### `kiro-audit` — new `check_tuned_profile` for the tuned-ppd pin

**What Changed**
- New audit section asserts `/etc/tuned/ppd_base_profile == performance` and `tuned-adm active == throughput-performance`. Catches the regression where the upstream `tuned` package's pacman install writes `ppd_base_profile=balanced` into the install target, short-circuiting `ppd.conf`'s `default=performance` fallback. Two bare-metal installs (Picard + Riker, both v26.05.28) landed on `balanced` instead of `throughput-performance` — kiro-audit gave 128/0/0 because it had no tuned-side check. This closes the gap so the kiro_final pin (kiro-calamares-config side) is verifiable instead of silent.
- Paired with the kiro_final write in [kiro-calamares-config](/home/erik/KIRO/kiro-calamares-config/CHANGELOG.md) — the write fixes the install, the audit check guarantees we notice if the pin is ever lost again.

**Technical Details**
- Helper handles the "tuned not installed" case (warn, skip), the missing-`tuned-adm`-binary case (warn, skip), and unknown active-profile string (fail with the actual value). Section title `tuned-ppd power profile`. Kernel-agnostic (tuned/tuned-ppd are not kernel-tied).
- Called between `check_resolved_config` and `check_tumbler` in `main()`.
- `bash -n` clean.

**Files Modified**
- `usr/local/bin/kiro-audit`

---

### `show_version` — query pacman at runtime instead of hardcoding

**What Changed**
- `show_version()` in `kiro-common.sh` was printing a hardcoded `version 1.0.0` + frozen `Created: 2026-04-20` line for 17 of the 18 `usr/local/bin/` scripts — directly violating the repo's own "Never hardcode a version string. Query the owning package." rule in CLAUDE.md. Only `kiro-audit` did it correctly (inline). The helper now resolves the caller's path and queries `pacman -Qqo` → `pacman -Q`, so `--version` matches what pacman knows; falls back to `<script> (not installed via pacman)` when run from a source tree. One central fix lifts all 17 scripts at once.

**Technical Details**
- Second parameter to `show_version` is now the script path (defaults to `$0`), so call sites that pass `"$0"` or `"$(basename "$0")"` continue to work; passing `${BASH_SOURCE[0]}` from a caller gives the most accurate resolution under symlinks.
- Uses `realpath` to follow symlinks before the pacman lookup (matches `kiro-audit`'s working pattern).
- `kiro-audit`'s inline `-v|--version` block migrated to call `show_version "$(basename "$0")" "${BASH_SOURCE[0]}"` instead of duplicating the pacman-query pattern. Single source of truth across all 18 scripts now.

**Files Modified**
- `usr/local/lib/kiro-common.sh`
- `usr/local/bin/kiro-audit`

---

### `kiro-audit` is now **kernel-agnostic**

**What Changed**
- `kiro-audit` is now **kernel-agnostic**. It used to hardcode `linux-lqx` in `check_kernel` and `check_mkinitcpio`, so any non-lqx Kiro install (linux-zen / linux-hardened / linux-cachyos / multi-kernel) reported 6 spurious FAILs — proven on a CachyOS install 2026-05-27 (`7.0.10-1-cachyos` installed cleanly, audit FAILed on "expected linux-lqx" + missing lqx vmlinuz/initramfs/packages/preset). Detection now happens at runtime; whatever kernel ships, the audit validates it. Last hardcoded component of the kernel-agnostic set — build-side selector (`kiro-iso-next`) and installer (`kiro_kernel` in `kiro-calamares-config-next`) were already done.

**Technical Details**
- New `detect_kernels()` helper: scans `/usr/lib/modules/*/pkgbase` (every Arch kernel package drops one), emits a sorted/deduped list. Shared by `check_kernel` + `check_mkinitcpio` so both reason from the same source.
- `check_kernel` rewritten: detects installed kernel(s), reports them, then per-kernel loops over `/boot/vmlinuz-${k}`, `/boot/initramfs-${k}.img`, `${k}` package, `${k}-headers`. The running-kernel match is now anchored on `/usr/lib/modules/$(uname -r)/pkgbase` rather than a substring match on `uname -r` — catches the mid-upgrade-before-reboot case as a WARN (not a hard FAIL).
- `check_mkinitcpio` preset block rewritten: per-kernel `${k}.preset` check via the same `detect_kernels`. The stock-`linux.preset`-leftover check is preserved but gated on `! pkg_installed linux` — when `linux` is the chosen kernel, the per-kernel loop covers it and the leftover check is skipped (no double-counting, no false FAIL).
- Man page (`kiro-audit.8`) — kernel section + mkinitcpio bullet rewritten to describe runtime detection; date bumped to 2026-05-28.
- `bash -n` clean. No script structure / template changes — only `check_kernel`, the preset block in `check_mkinitcpio`, and the new helper.

**Files Modified**
- `usr/local/bin/kiro-audit`
- `usr/share/man/man8/kiro-audit.8`

---

### `kiro-enable-ssh`: pacman -Sy + liveuser password on the live ISO

**What Changed**
- `kiro-enable-ssh` now refreshes the pacman database (`pacman -Sy`) before installing openssh — the live ISO's seeded `/var/lib/pacman/sync/` can be empty or stale, so without this the install would fail (or warn loudly).
- On the **live ISO only** (detected via `/run/archiso/bootmnt`), the script now sets `liveuser`'s password to `erik`. Without a password, sshd's password auth refuses the login even after the daemon is up — so the previously-correct opt-in was silently unusable for `liveuser`. The earlier "live sshd is root-only" assumption was wrong: the airootfs `sshd_config.d/10-archiso.conf` permits `PasswordAuthentication yes` + `PermitRootLogin yes` with no `AllowUsers`/`DenyUsers` restriction — the real blocker was just the missing password.

**Technical Details**
- New step ordering in `main()`: refresh pacman db → install openssh → enable sshd → open firewall → set liveuser password (live-ISO-gated).
- `/run/archiso/bootmnt` is the canonical live-ISO marker (archiso always mounts the boot medium there). On an installed system the directory doesn't exist → the password step is a no-op, preserving install-side behaviour.
- The password step uses `bash -c "echo 'liveuser:erik' | chpasswd"` wrapped in `execute_or_dryrun` so `--dry-run` reports the action without making the change.
- Purpose / Why header updated to document both additions.
- `bash -n` clean.

**Files Modified**
- `usr/local/bin/kiro-enable-ssh`

---

### Garuda imports — 5 small tuning adoptions (kernel-agnostic)

**What Changed**
- After comparing edu-system-files against Garuda Mokka's tuning footprint (live ISO over SSH, 2026-05-28), 5 small additions adopted. Everything Garuda ships system-tweaks-wise comes from one tiny package (`garuda-common-settings`); most was already in our set or weaker than ours, but five items were clean wins. Full analysis written to `kiro-iso/docs/garuda-comparison-2026-05-28.md`.
- **New project rule:** every Kiro system tuning addition MUST be kernel-agnostic — works on linux-cachyos (default), linux-zen (fallback), or anything the user pacman-installs later. All 5 adoptions verified against this rule.

**Technical Details**
1. **systemd-oomd** enabled + tuned. Three drop-ins (oomd global + system slice + user slice) plus a `services-systemd.conf` enable line in **both** kiro-calamares-config and kiro-calamares-config-next so the daemon actually runs on installed systems. Policy: `ManagedOOMMemoryPressure=kill` at `80%` pressure for `20s`. Kicks in BEFORE the kernel OOM killer (which only fires when memory is already exhausted), so the desktop stays responsive on 4-8 GiB systems. Not mandatory in services-systemd — kernel OOM is the fallback.
2. **Intel ME blacklist** (`mei`, `mei_me`). Closes a userspace attack surface that has hosted multiple RCE CVEs (e.g. SA-00086). Does not disable ME itself (only BIOS or `me_cleaner` can), only removes the kernel-side hook. AMD machines load nothing here anyway.
3. **`options btusb reset=1`**. Fixes the common "BT works on cold boot, dead after suspend/resume" issue on Intel AX2xx and Realtek RTL8822 combo cards.
4. **Disable kernel zswap** via tmpfile. With zram-generator providing swap, leaving zswap on means double-compression (zswap on cache, then zstd again as it hits zram). Wasted CPU.
5. **NetworkManager `unmanaged-lo`**. Silences the boot-time warning where NM complains about the loopback interface it shouldn't be managing.
- New `check_garuda_imports()` function in `kiro-audit` verifying each file's presence/content + that `systemd-oomd` is enabled, active, mei modules aren't loaded, and zswap reads `0` at runtime. Wired into `main()` between `check_modprobe_thp` and `check_permissions`.
- `--fix` mode added on the systemd-oomd-not-enabled FAIL.
- All file headers cross-reference the analysis doc in kiro-iso so the rationale chain is one click away.
- Companion edit in `CLAUDE.md` records the kernel-agnostic rule under script conventions.
- `bash -n` clean.

**Plus:** removed the `multilib missing from pacman.conf` WARN from `check_pacman_repos`. Multilib is intentionally not shipped (32-bit Wine/Steam libs — not Kiro's target audience); users who want it enable it in one click via ATT. The audit row was noise — silence is the correct signal for a deliberate design choice. Replaced with an inline comment explaining the omission. `syscheck.md` updated to retire the "expected WARN" carve-out.

**Files Modified**
- `etc/systemd/oomd.conf.d/10-kiro-oomd.conf` (new)
- `etc/systemd/system/system.slice.d/10-kiro-oomd-per-slice.conf` (new)
- `etc/systemd/user/slice.d/10-kiro-oomd-per-slice.conf` (new)
- `etc/modprobe.d/blacklist-intel-me.conf` (new)
- `etc/modprobe.d/bluetooth-usb.conf` (new)
- `etc/tmpfiles.d/disable-zswap.conf` (new)
- `etc/NetworkManager/conf.d/unmanaged-lo.conf` (new)
- `usr/local/bin/kiro-audit` (added `check_garuda_imports`)
- `CLAUDE.md` (new "Kernel-agnostic rule" subsection)

Companion changes outside this repo:
- `kiro-calamares-config/etc/calamares/modules/services-systemd.conf` (enable systemd-oomd, non-mandatory)
- `kiro-calamares-config-next/etc/calamares/modules/services-systemd.conf` (same)
- `kiro-iso/docs/garuda-comparison-2026-05-28.md` (new — full analysis)

## 2026.05.26

**What Changed**
- `kiro-audit` now checks that `logrotate.timer` is enabled. Kiro enables it on the installed system via the Calamares `services-systemd` module so file-based logs (`pacman.log`, Xorg/app logs) rotate; journald rotates its own store separately. The audit `WARN`s (not `FAIL`s) when the timer is disabled and offers a `--fix` that runs `systemctl enable logrotate.timer`. `man-db.timer` was reviewed at the same time and intentionally left unchecked — it is not enabled on Kiro (marginal benefit vs periodic wakeup churn).

**Technical Details**
- New block in `check_services()` beside the firewalld check, using the established `pass`/`warn` + `apply_fix` pattern. `is-enabled` is authoritative: a fresh install can read active-but-disabled, which won't persist across reboot. Mirrors the matching checks added the same day to `/syscheck` (item 15) and the ATT Dev page's "System integrity (kiro-audit mirror)" group.

**Files Modified**
- `usr/local/bin/kiro-audit`

## 2026.05.25

**What Changed**
- `kiro-audit` bootloader detection made robust. The UEFI branch now identifies systemd-boot via `bootctl is-installed` (authoritative ESP state) instead of grepping `efibootmgr` for the literal label `Linux Boot Manager`, and the GRUB checks (UEFI and BIOS) now also accept the `grub` package being installed, not just a `/boot/grub` directory. Previously a systemd-boot machine could report `WARN UEFI system but bootloader type unclear` when efibootmgr was unavailable or the firmware entry was relabeled — surfaced on a systemd-boot install during a system audit.

- Removed the dead HDD `fifo_batch` tuning rule from `60-ioschedulers-tuning.rules`. It set `ATTR{queue/iosched/fifo_batch}="32"` on rotating `sd*` disks, but `60-io-scheduler.rules` puts those same disks on BFQ, and BFQ exposes no `fifo_batch` (it is an mq-deadline tunable) — so the write always silently no-oped. This was the `[FAIL]` newly surfaced by the 2026.05.24 kiro-lint block-device ATTR-target fix. Confirmed on the Kiro VB VM: `sda` is `rotational=1` on `[bfq]`, and its `queue/iosched/` dir contains `slice_idle`/`low_latency`/… but no `fifo_batch`.

- Corrected the SSD comment in the same file. It claimed "queue/iosched/ does not exist under mq-deadline so slice_idle_us is unavailable" — both wrong: mq-deadline *does* expose `queue/iosched/` (with `fifo_batch`, `read_expire`, etc.), and `slice_idle_us` is a BFQ tunable, not mq-deadline's. The conclusion (no SSD tuning) was always fine; the reasoning was false. Rewritten to state SSDs run mq-deadline, whose defaults already suit them.

- `kiro-enable-ssh` now opens SSH in the firewall as well as enabling the service. After enabling `sshd` it allows the `ssh` service in firewalld (`firewall-cmd --permanent --add-service=ssh`, then `--reload` if the daemon is running). Previously the script only installed/enabled sshd and silently relied on firewalld's default `public` zone keeping `ssh` open — so on any hardened or non-default zone the "one-command opt-in" would report success yet leave the user unreachable. Discovered while connecting to picard, whose firewalld is active: SSH worked (default zone permits it) but ICMP and mDNS were dropped, so `picard.local` would not resolve and only the LAN IP worked.

**Technical Details**
- The HDD rule's own comment was self-contradictory ("sets HDDs to BFQ, so fifo_batch is available" — BFQ is precisely why it is *not* available). Replaced the rule + comment with a comment documenting why no iosched tuning happens here (HDDs run BFQ, whose defaults already suit mechanical disks). The NVMe `io_poll_delay` rule in the same file is unaffected and still verifies PASS.
- *(kiro-enable-ssh)* The firewall step is guarded by `command -v firewall-cmd` so it is skipped silently when firewalld is not installed, and the `--reload` only runs when `systemctl is-active --quiet firewalld` succeeds (so `--permanent` still writes the config offline if firewalld is stopped). The `--add-service` is idempotent — firewalld returns `ALREADY_ENABLED` (exit 0) when the rule is already present, so it is safe under the script's `set -Euo pipefail` + ERR trap. Header `Purpose`/`Why`, the `--help` description, and the man page (NAME, DESCRIPTION, a new step 3, and a `firewall-cmd(1)` SEE ALSO) were updated to match.

**Files Modified**
- `etc/udev/rules.d/60-ioschedulers-tuning.rules`
- `usr/local/bin/kiro-enable-ssh`
- `usr/share/man/man8/kiro-enable-ssh.8`

## 2026.05.24

**What Changed**
- Stopped `62-network-optimization.rules` from emitting two boot-time `ethtool` errors on machines with a consumer Intel NIC (I217/I218/I219, e1000e driver). The rule applied server-NIC tuning knobs to all e1000e devices, which they reject.
- Fixed a false-positive `[FAIL]` in `kiro-verify`: its config-presence list still expected `10-kiro-session.conf` at the old `multi-user.target.wants/systemd-logind.service.d/` path. The drop-in was moved to the canonical `systemd-logind.service.d/` path on 2026.05.22, but the verifier's expected-path list was never updated to match.
- Added graphical privilege escalation: a new `ensure_root()` helper in `kiro-common.sh`, wired into the 5 root-requiring scripts (`kiro-diag`, `kiro-audit`, `kiro-verify`, `kiro-enable-ssh`, `kiro-pci-latency`). Forgetting `sudo` now pops up a polkit password dialog in a graphical session (or falls back to a terminal `sudo` prompt over SSH/tty) instead of erroring out.
- Fixed `kiro-diag` hanging indefinitely at the Bluetooth section when the bluetooth service is inactive.
- Expanded `kiro-audit` to match current config drift: the udev check now validates all 10 shipped rule files (was 2), plus new checks for systemd drop-ins, Intel/Realtek ethernet modprobe configs, and the THP tmpfiles drop-in; help/header text updated for auto-elevation.
- Fixed the ripple from the `pci-latency`→`kiro-pci-latency`, `skel`→`kiro-skel`, `get-nemesis`→`kiro-get-nemesis` script renames: renamed the systemd unit to `kiro-pci-latency.service` (ExecStart, enable symlink, and `kiro-verify`/man-page references all updated), renamed the 3 orphaned man pages, and corrected the README tool table.
- In-depth review of `kiro-verify`: fixed an IO-scheduler false-`FAIL` (it expected `mmcblk` → `bfq`, but `60-io-scheduler.rules` sets non-rotational `mmcblk` → `mq-deadline`), and added the missing `khugepaged/scan_sleep_millisecs=10` THP check. Its 38-entry config-presence list was verified complete and accurate against the shipped tree (no changes).
- In-depth review of `kiro-lint`, two fixes to the udev ATTR-target check: (1) block-device ATTR writes (IO schedulers, read-ahead, fifo_batch — the most common kind) were **never verified**, always `[SKIP]`, because the device-type classifier glob-matched the `KERNEL==` value against case patterns but the value literally contains glob metacharacters (`sd[a-z]*`) and never matched its own pattern — replaced with substring family detection; (2) rules that match by `SUBSYSTEM==` rather than `KERNEL==` (the `power/control` writes in 61-audio-power and 64-gpu) were also skipped — added a subsystem resolver that searches `/sys/bus/<sub>/devices` and `/sys/class/<sub>`. Together these took the verified-write count on a SATA box from 5 → 19 (remaining SKIPs are genuine: no nvme/vd/wifi/backlight present, unloaded modules).
- Reviewed `kiro-probe` (a thin `hw-probe` upload wrapper — correctly uses per-command `sudo`, no changes beyond the below) and from it caught a systemic bug: `log_error` is the `kiro-common.sh` ERR-trap handler (`log_error <lineno> <cmd>`), but 13 scripts called it with a plain message string, rendering a misleading "⚠️ ERROR DETECTED / Line: <message> / Waiting 10 seconds…" banner (no actual wait) on their error paths. Converted all 15 sites — 12 identical `Unknown option: $arg` arg-parse errors plus 3 bespoke messages (rate-mirrors missing, no-internet, setpci-not-found) — to the `echo "${RED}…${RESET}" >&2` convention already used by kiro-diag/kiro-lint. `kiro-audit` is excluded: it's standalone and its own `log_error` is a message function, so its call is correct.
- Eliminated the *remaining* boot-time `ethtool` error on the `62-network-optimization.rules` e1000e path. Even after the knob-split above (correct single `rx-usecs 0`), the command still failed exit 1 every boot on picard — a separate cause: a udev net-rename race, not an unsupported knob. Fixed by matching the rename `move` event and guarding the call so it can no longer log a failure. Found during a syscheck on picard (booted on the prior package; the split fix removed the EINVAL knobs but not this race).

**Technical Details**
- *(ethtool)* The rule lumped `e1000e` together with the server NICs (`igb|ixgbe|i40e`) and assumed shared capabilities. On the I219-V two RUN commands failed every boot: `ethtool -C $name rx-usecs 0 rx-frames 0 tx-usecs 0 tx-frames 0` (exit 1 — consumer e1000e only supports `rx-usecs`, the per-frame/tx knobs return EINVAL) and `ethtool -K $name gso on` (exit 92 — GSO is already on by default and fixed, so setting it returns EOPNOTSUPP).
- *(ethtool)* Split `e1000e` onto its own coalescing line using only the supported `rx-usecs 0`; left the full four-knob line for `igb|ixgbe|i40e`. Dropped `e1000e` from the GSO line entirely. Networking was never affected — this was cosmetic boot-log noise.
- *(kiro-verify)* The expected path was a leftover from the pre-2026.05.22 layout and even contained an impossible drop-in location (`*.target.wants/` holds symlinks, not service override dirs). The file ships and applies correctly on picard (`systemctl show systemd-logind` confirms `TimeoutStopUSec=10s`, `Restart=on-failure`), so this was purely a stale check, not a missing config. Corrected the list entry to `/etc/systemd/system/systemd-logind.service.d/10-kiro-session.conf`.
- Both found via `dmesg`/`journalctl` and `kiro-verify` on picard (bare-metal Kiro v26.05.24), traced to the package with `pacman -Qo`. Shared package, so the fixes improve both the production and `-next` ISOs.
- *(ensure_root)* Re-execs via `exec pkexec env TERM="$TERM" "$self" "$@"` when a display is present and `pkexec` exists, else `exec sudo`. `TERM` is passed through `env` because `pkexec` scrubs the environment, which would otherwise strip colored output. Uses `${BASH_SOURCE[-1]}` so the original script path resolves whether invoked by full path, bare name via `PATH`, or from inside a function. `kiro-audit` is self-contained (does not source `kiro-common.sh`), so it carries its own copy of the helper — must be kept in sync. `--help`/`--version` are handled before `ensure_root`, so they never trigger a password prompt.
- *(kiro-diag)* `bluetoothctl show` blocks on D-Bus when `bluetoothd` is down; it is now skipped entirely when the service is inactive and wrapped in `timeout 3` when active.
- *(kiro-pci-latency.service)* Renamed the unit from `pci-latency.service` to `kiro-pci-latency.service` and repointed `ExecStart` to `/usr/local/bin/kiro-pci-latency` (the old path was deleted by the script rename and would fail `203/EXEC` at boot). Recreated the `multi-user.target.wants/` enable symlink with the corrected `../kiro-pci-latency.service` target, and updated the unit-name references in `kiro-verify` (config list + oneshot result check) and the man pages.
- *(man pages)* Renamed with `git mv` (history preserved); content rewritten with `perl` using a guard that preserves the unchanged `/etc/skel` system path. Service-unit path references were updated to `kiro-pci-latency.service` to match the rename.
- *(kiro-verify)* `check_io_schedulers` expected `mmcblk*` → `bfq`, contradicting `60-io-scheduler.rules`, which groups `mmcblk[0-9]*` with non-rotational `sd*` and sets `mq-deadline`; since eMMC/SD are always non-rotational this was a guaranteed false `FAIL` on any machine with an mmcblk device. Also added a `khugepaged/scan_sleep_millisecs == 10` check (warn-level, mirrors `max_ptes_none`) — the 4th value `thp-tuning.conf` writes but the verifier wasn't checking.
- *(kiro-lint)* `_sysfs_attr_exists` chose its sysfs search base with `case "$kernel_pat" in sd[a-z]*) …`, but `$kernel_pat` holds the literal rule string `sd[a-z]*`, which the glob `sd[a-z]*` cannot match (the `[a-z]` class wants a letter, the string has `[`). So `sd*`/`vd*`/`|`-combined KERNELs fell through to `return 2` (SKIP); only `nvme*n*` matched by accident. Replaced the case with `[[ "$kernel_pat" == *sd* … ]]` substring tests, and dropped a dead `pfx_filter` local. Separately, `check_udev_attr_targets` now also extracts `SUBSYSTEM==` and falls back to a new `_sysfs_subsystem_attr_exists` resolver (searches `/sys/bus/<sub>/devices` then `/sys/class/<sub>`) when a rule has no `KERNEL==`, so the `power/control` / `autosuspend_delay_ms` writes in 61-audio-power and 64-gpu are verified instead of skipped. `KERNEL==` still takes precedence when both are present.
- *(ethtool rename race)* The rule fired on `ACTION=="add"` while the NIC still carried its transient kernel name `eth0`; systemd then renamed it to `enp0s31f6` (a `move` uevent) before udev's queued `ethtool -C eth0 …` exec'd, so the command hit a now-nonexistent `eth0` and exited 1. Confirmed harmless on picard: `ethtool -C enp0s31f6 rx-usecs 0` returns exit 0 and `rx-usecs` is already 0 — pure boot-log noise, networking never affected. Fix: match `ACTION=="add|move"` so the knob is (re)applied against the final renamed name, and wrap each `RUN` in `/bin/sh -c '… || true'` so the racing add-time attempt against the stale name never trips udev's "Process failed" warning. Applied to all three Intel branches (`igb|ixgbe|i40e` coalesce, `e1000e` rx-usecs, `ixgbe|i40e` GSO). The non-Intel branches (r8169 / Broadcom / Mellanox / WiFi) share the same race but no fleet hardware currently exercises them, so they were left unchanged. `udevadm verify` passes on the edited file.

**Files Modified**
- [etc/udev/rules.d/62-network-optimization.rules](etc/udev/rules.d/62-network-optimization.rules)
- [usr/local/bin/kiro-verify](usr/local/bin/kiro-verify)
- [usr/local/lib/kiro-common.sh](usr/local/lib/kiro-common.sh)
- [usr/local/bin/kiro-diag](usr/local/bin/kiro-diag), [usr/local/bin/kiro-audit](usr/local/bin/kiro-audit), [usr/local/bin/kiro-enable-ssh](usr/local/bin/kiro-enable-ssh), [usr/local/bin/kiro-pci-latency](usr/local/bin/kiro-pci-latency), [usr/local/bin/kiro-lint](usr/local/bin/kiro-lint)
- `log_error` sweep: [kiro-probe](usr/local/bin/kiro-probe), [kiro-get-mirrors](usr/local/bin/kiro-get-mirrors), [kiro-fix-mirrors](usr/local/bin/kiro-fix-mirrors), [kiro-which-vga](usr/local/bin/kiro-which-vga), [kiro-fix-pacman-keys](usr/local/bin/kiro-fix-pacman-keys), [kiro-fix-gpg-conf](usr/local/bin/kiro-fix-gpg-conf), [kiro-skel](usr/local/bin/kiro-skel), [kiro-install-tools](usr/local/bin/kiro-install-tools), [kiro-fix-pacman-conf](usr/local/bin/kiro-fix-pacman-conf), [kiro-iso-version](usr/local/bin/kiro-iso-version), [kiro-get-nemesis](usr/local/bin/kiro-get-nemesis), [kiro-set-cores](usr/local/bin/kiro-set-cores) (kiro-enable-ssh, kiro-pci-latency already listed above)
- [etc/systemd/system/kiro-pci-latency.service](etc/systemd/system/kiro-pci-latency.service) (renamed from `pci-latency.service`; `multi-user.target.wants/` enable symlink recreated)
- `usr/share/man/man8/{kiro-pci-latency,kiro-skel,kiro-get-nemesis}.8` (renamed from `pci-latency.8`, `skel.8`, `get-nemesis.8`)
- [README.md](README.md)

## 2026.05.22

**What Changed**
Moved the `systemd-logind.service.d/10-kiro-session.conf` drop-in out of `multi-user.target.wants/` to the canonical `systemd-logind.service.d/` path so its settings are actually applied on Kiro installs.

**Technical Details**
- Drop-in was nested at `etc/systemd/system/multi-user.target.wants/systemd-logind.service.d/10-kiro-session.conf`. systemd parses `*.target.wants/` as a list of symlinks-to-units, not a place for service override directories, so it logged at every boot and every `daemon-reload`: `multi-user.target: Wants dependency dropin .../systemd-logind.service.d is not a symlink, ignoring`. The drop-in (`TimeoutStopSec=10s`, `Restart=on-failure`, `RestartSec=5s`, `KillMode=mixed`, `KillSignal=SIGTERM`) was being silently discarded on every install that shipped this package.
- Fix is a pure `git mv` to `etc/systemd/system/systemd-logind.service.d/10-kiro-session.conf` — no content change. Sibling `pci-latency.service` symlink in `multi-user.target.wants/` was already correct and was left in place.
- Found by `journalctl -p err -b` on picard (bare-metal Kiro v26.05.19), then traced to the package via `pacman -Qo`.

**Files Modified**
- `etc/systemd/system/systemd-logind.service.d/10-kiro-session.conf` (moved from `multi-user.target.wants/`)

## 2026.05.21

**What Changed**
Aligned `etc/samba/smb.conf.nemesis` with the personal `arcolinux-nemesis` template. Casing for the Samba share path normalised on the lowercase `Shared` form (was `SHARED`).

**Technical Details**
- `[SAMBASHARE] path = /home/erik/SHARED` → `/home/erik/Shared`; comment header updated to match.
- Decision came out of the HQ cross-stack audit between `arcolinux-nemesis` (personal install scripts) and `edu-system-files` (Kiro block). The two repos shipped functionally identical templates that differed only on casing; `Shared` wins as the canonical form because `arcolinux-nemesis` actively writes `/etc/samba/smb.conf` from its own template on Erik's machines, so aligning here prevents churn.
- The other two collisions found in the audit (zram-generator.conf, 90-memory-accounting.conf) were resolved on the nemesis side by deleting the offending nemesis scripts — `edu-system-files` keeps ownership of those system files unchanged.

**Files Modified**
- [etc/samba/smb.conf.nemesis](etc/samba/smb.conf.nemesis)

## 2026.05.20

**What Changed**
Added the mandatory `Purpose:` / `Why:` header block to 18 scripts in `usr/local/bin/` to bring them in line with the canonical bash template in `~/.claude/CLAUDE.md`.

**Technical Details**
- Inserted a `# Purpose:` prose block (what the script does) followed by a `# Why:` line (motivation) into each script's existing `#####` banner header, between the `DO NOT JUST RUN THIS` warning and the closing banner line.
- No functional code changes — headers only. Existing `set -Euo pipefail`, `SCRIPT_DIR`, sourcing of `kiro-common.sh`, and arg parsing all left untouched.
- `kiro-audit` header refreshed: dropped the old short "verify the install is correct" line and replaced with the full Purpose/Why pair that lists what the audit actually checks (kernel, microcode, mkinitcpio, audio, Calamares cleanup, kiro_final, repos, DEs, SDDM, groups, services, permissions, bootloader, packages).
- Brings these scripts into compliance so anyone opening the file can tell what it does without reading the body — matches the standard set by Kiro-HQ's `up.sh` / `setup.sh` / `cleanup.sh`.

**Files Modified**
- `usr/local/bin/get-nemesis`
- `usr/local/bin/kiro-audit`
- `usr/local/bin/kiro-diag`
- `usr/local/bin/kiro-enable-ssh`
- `usr/local/bin/kiro-fix-gpg-conf`
- `usr/local/bin/kiro-fix-mirrors`
- `usr/local/bin/kiro-fix-pacman-conf`
- `usr/local/bin/kiro-fix-pacman-keys`
- `usr/local/bin/kiro-get-mirrors`
- `usr/local/bin/kiro-install-tools`
- `usr/local/bin/kiro-iso-version`
- `usr/local/bin/kiro-lint`
- `usr/local/bin/kiro-probe`
- `usr/local/bin/kiro-set-cores`
- `usr/local/bin/kiro-verify`
- `usr/local/bin/kiro-which-vga`
- `usr/local/bin/pci-latency`
- `usr/local/bin/skel`

---

## 2026.05.19 (session 5)

**What Changed**
Major expansion of `kiro-diag` with new sections; fixes to `kiro-lint` and `kiro-verify`; stale CUPS check removed from `kiro-audit`.

**Technical Details**
- `kiro-diag` fully rewritten: replaced raw `tput` calls with library color vars, added `_field()` helper, structured into named section functions. New sections: Hardware (CPU, RAM, lsblk), GPU (Intel + AMD + NVIDIA with drivers), Storage (df -h, swap), Network (ip -br), Audio (PipeWire/WirePlumber/PulseAudio via pgrep), Bluetooth (bluez state + adapter), Desktop (DM, WM via pgrep, sessions), Kernel (governor, cmdline), Bootloader (efibootmgr-based detection for systemd-boot/GRUB/rEFInd/Limine), Packages (count, paru/yay status), Temperatures (sensors). System section gained uptime, virtualization, timezone, locale, Kiro package version.
- `kiro-diag` fixes: `log_error` → `echo+RED` for unknown option; NVIDIA driver check now parses `lspci -nnk` directly; nvidia-drm.modeset checks `/proc/cmdline` first then systemd-boot then grub; package version queries installed path not `$BASH_SOURCE`; ISO fields split into release/codename/build; `ohmychadwm` added to WM detection list; Intel GPU detection added.
- `kiro-lint`: fixed `log_error` misuse (ERR trap handler called with plain string); added `w*` to `_sysfs_attr_exists` network branch so `KERNEL=="w*"` udev rules are verified instead of silently skipped.
- `kiro-verify`: corrected IO scheduler expectation for `sd*` SSDs (mq-deadline, not bfq — matches the udev rule); added 3 missing deployed config files to presence check (`dmesg-nopasswd`, `10-kiro-mdns.conf`, `10-kiro-session.conf`).
- `kiro-audit`: removed stale `cups-permissions.conf` tmpfiles.d presence check; simplified CUPS fix branches to always use `chmod 600` directly.

**Files Modified**
- `usr/local/bin/kiro-diag`
- `usr/local/bin/kiro-lint`
- `usr/local/bin/kiro-verify`
- `usr/local/bin/kiro-audit`

---

## 2026.05.19 (session 4)

**What Changed**
Removed the stale `cups-permissions.conf` tmpfiles.d check from `kiro-audit` — the file is no longer deployed on the system.

**Technical Details**
- Dropped the `[[ -f /etc/tmpfiles.d/cups-permissions.conf ]]` presence check that would FAIL if the file was absent.
- Simplified `classes.conf` and `printers.conf` fix branches: removed the conditional that called `systemd-tmpfiles --create`; both now always use `chmod 600` directly.

**Files Modified**
- `usr/local/bin/kiro-audit`

---

## 2026.05.19 (session 3)

**What Changed**
Added `--fix` mode to `kiro-audit` that auto-remediates known fixable failures. Fixed `--version` to read the version from the owning pacman package at runtime instead of a hardcoded string.

**Technical Details**
- `apply_fix "description" cmd [args...]` helper: in `--fix` mode prints the description and runs the command, incrementing `FIXED` on success; in read-only mode prints a `FIX?` hint showing what would run. No `eval` — command and args passed directly via `"$@"`.
- 8 fixable checks wired: 6 archiso leftover file/dir deletions (`10-archiso.conf`, `.automated_script.sh`, `.zlogin`, `getty@tty1` drop-in, `g_wheel`, `49-nopasswd_global.rules`), `systemctl mask pacman-init`, and `systemd-tmpfiles --create` for CUPS permissions (falls back to `chmod 600` if the `tmpfiles.d` conf is absent).
- Summary shows `FIXED: N` when `--fix` is used; final message says "re-run to confirm" rather than hard-failing when fixes were applied — FAIL counter still reflects issues found pre-fix.
- `--version` now runs `pacman -Qqo "$(realpath "${BASH_SOURCE[0]}")"` to get the owning package name, then `pacman -Q "$pkg"` to print `<pkg> <version>`. Falls back gracefully when not installed via pacman.

**Files Modified**
- `usr/local/bin/kiro-audit`

---

## 2026.05.19 (session 2)

**What Changed**
Added `kiro-enable-ssh` — a one-step script that installs `openssh` and immediately enables/starts `sshd`. Fixed incorrect use of `log_error` for a user-facing root-check message.

**Technical Details**
- Script follows the Phase 2 pattern: sources `kiro-common.sh`, supports `--help`/`--version`/`--dry-run`, requires root via `[[ $EUID -ne 0 ]]` guard
- `log_error` in `kiro-common.sh` is the ERR trap handler — it takes `lineno`/`cmd` params, not a message string. Calling it with a plain string produces the full `⚠️ ERROR DETECTED` banner with the message treated as a line number. Root-check failures (and any user-facing error before the trap can fire) must use `echo "${RED}...${RESET}" >&2` instead
- Man pages belong in `usr/share/man/man8/` (maps to `/usr/share/man/man8/` on deploy) — the path is correct. `mandb` runs on a daily systemd timer (`man-db.timer`) with up to 12h random delay, not at boot. Run `sudo mandb` manually after deploying new pages to get immediate tab completion

**Files Modified**
- `usr/local/bin/kiro-enable-ssh` (new)
- `usr/share/man/man8/kiro-enable-ssh.8` (new)

---

## 2026.05.19

**What Changed**
Added `kiro-lint` — a static config analyser that checks the `etc/` tree before deployment.

**Technical Details**
Four checks implemented:
- **Sysctl duplicate keys**: parses each `sysctl.d/*.conf`, joins backslash-continuation lines, flags any key that appears more than once in the same file (last write wins, earlier value is silently lost)
- **Modprobe params vs sysfs**: for each `options <driver> param=val` in `modprobe.d/`, verifies the param is exposed under `/sys/module/<driver>/parameters/`; skips gracefully when the module isn't loaded; detected `snd_hda_intel.stateful_codec` as absent from lqx 7.0.9 kernel
- **Cross-file conflicts**: builds a map of all modprobe param values, detects same driver/param set to different values across files, then checks udev `ATTR{}` write targets for param names that match — flags anything where udev would silently override the modprobe value at runtime
- **Udev ATTR write targets**: extracts `ATTR{path}="value"` write assignments (distinguished from `==` match conditions via PCRE negative lookbehind), resolves the KERNEL= pattern to a sysfs search base, and verifies the attribute path exists on a live device; SKIPs cleanly when no matching hardware is present
- Script accepts `--source <path>` to analyse a repo tree before deployment (default: `/` for installed files); no root required

**Files Modified**
- `usr/local/bin/kiro-lint` (new)
- `TODO.md`
- `CHANGELOG.md`

---

## 2026.05.18 (session 3)

**What Changed**
Complete audit and fix of all `etc/` configuration files — sysctl, udev rules, systemd drop-ins, modprobe options. 23 issues resolved across Critical / High / Medium / Low / Documentation categories. Every config file the package ships is now safe to deploy on a general desktop or laptop without hardware-specific breakage.

**Technical Details**
- **Critical**: `probe_mask=1` removed from `audio-hda.conf` (was blocking HDMI audio by limiting HDA bus scan to first codec); `jackpoll_ms=0` → `500` (0 disabled headphone jack detection); `61-audio-power.rules` was a verbatim copy of `60-io-scheduler.rules` — replaced with correct USB/PCIe audio power management; `DPRINTK=1` removed from `intel-ethernet.conf` (was flooding journal on any Intel e1000e NIC)
- **High**: `kernel.sysrq=0` → `244` (REISUB bitmask: R+E+I+S+U+B); `ptrace_scope=2` → `1` (2 breaks gdb/strace/IDE debuggers); `DefaultTimeoutStartSec=10s` → `30s` (10s killed databases and Samba on first start); watchdog block commented out (iTCO_wdt and sp5100_tco are blacklisted so `/dev/watchdog` never exists); journal `Storage=volatile` → `persistent` (volatile lost all logs on reboot); journald file had three concatenated blocks with conflicting duplicate keys — rate limiting ended up clobbered to 0/0 (disabled entirely); NVIDIA `power/control=auto` udev rule removed (causes GPU hangs on GTX 900/1000 series)
- **Medium**: `vm.dirty_ratio`/`vm.dirty_background_ratio` removed (silently ignored when `dirty_bytes` is set); duplicate sysctl keys deduplicated (kptr_restrict×2, netdev_max_backlog×2, tcp_fastopen×2, entire BBR/fq block×2); NVMe `set-feature -f 2` rule removed (feature ID 2 is Write Atomicity Normal, not APST); `hdparm -M 128` removed (was mislabelled as TRIM — actually Acoustic Management, mostly ignored by modern drives); `68-sound-power.rules` had `power_save=10` conflicting with `modprobe.d` `power_save=0`; `realtek-ethernet.conf` invalid r8169 parameters stripped and `use_dac=1` reverted to safe default; `amdgpu.conf` instability warning added for early Vega/Navi
- **Low**: `kernel.unprivileged_userns_clone` removed (hardened-kernel-only sysctl, causes errors on vanilla Arch); `66-input-optimization.rules` rewritten — all four previous rules were no-ops (non-existent procfs path, fake libinput env vars, wrong usbhid jitter direction); `DefaultTasksMax=infinity` → `65536`; user subsequently refined the USB HID autosuspend rules to correctly match on `usb_interface` and write to the parent device node via `dirname %p`
- **Documentation**: `overcommit_ratio=50` comment updated to note it is ignored when `overcommit_memory=1`; `sched_autogroup_enabled=0` trade-off documented (correct for single-user audio desktop, reduces fairness on multi-user systems); `nvidia.conf` `NVreg_InitializeSystemMemoryAllocations=0` single-user caveat added

**Files Modified**
- `etc/modprobe.d/audio-hda.conf`
- `etc/modprobe.d/amdgpu.conf`
- `etc/modprobe.d/intel-ethernet.conf`
- `etc/modprobe.d/nvidia.conf`
- `etc/modprobe.d/realtek-ethernet.conf`
- `etc/sysctl.d/99-kiro-optimizations.conf`
- `etc/systemd/journald.conf.d/10-kiro-journal.conf`
- `etc/systemd/system.conf.d/10-kiro-system.conf`
- `etc/udev/rules.d/61-audio-power.rules`
- `etc/udev/rules.d/64-gpu-optimization.rules`
- `etc/udev/rules.d/65-storage-optimization.rules`
- `etc/udev/rules.d/66-input-optimization.rules`
- `etc/udev/rules.d/68-sound-power.rules`

---

## 2026.05.18 (session 2)

**What Changed**
All 33 scripts in `usr/local/bin/` that were not sourcing the shared library have been updated. Every script in the project now sources `/usr/local/lib/kiro-common.sh` for uniform logging, colors, and error handling.

**Technical Details**
Scripts were processed in four tiers:
- **Tier 1** (16 scripts): Standard transform — `#set -e` replaced with `set -Euo pipefail`, source block added, echo banners replaced with `log_section`/`log_info`/`log_success`/`log_warn`/`log_error`
- **Tier 2** (9 scripts): Same as Tier 1 plus removal of inline tput color variable blocks and inline `tput setaf`/`tput sgr0` calls, replaced by library log functions
- **Tier 3** (7 scripts): Careful handling — duplicate local `check_connectivity()` in `var` removed in favour of the library's version; ANSI display code in `sysinfo`, `sysinfo-retro`, `fetch`, `hfetch`, `sfetch` preserved untouched (display formatting, not logging); custom domain functions in `fix-sddm-conf` and `get-chadwm`/`get-sddm-simplicity` kept and cleaned of tput calls
- **Tier 4** (1 script): `pci-latency` — shebang changed from `#!/usr/bin/env sh` to `#!/bin/bash`; `set +e` preserved intentionally (script must continue on setpci failures); `set -Euo pipefail` deliberately omitted
- `get-arcolinux-nemesis` turned out to be a symlink to `get-nemesis` — one edit covered both
- Deprecated `$[count+1]` arithmetic replaced with `$((count+1))` in `get-chadwm` and `get-sddm-simplicity`
- `remove-socials` rm calls changed to `rm -f` to be safe under `set -Euo pipefail`
- All 44 scripts syntax-checked with `bash -n` — zero errors

**Files Modified**
- `usr/local/bin/iso`
- `usr/local/bin/edu-get-mirrors`
- `usr/local/bin/edu-probe`
- `usr/local/bin/edu-set-cores`
- `usr/local/bin/edu-which-vga`
- `usr/local/bin/edu-fix-archlinux-servers`
- `usr/local/bin/edu-fix-pacman-gpg-conf`
- `usr/local/bin/get-linux-mainline-x64v3-from-chaotic-repo`
- `usr/local/bin/get-linux-nitrous-from-chaotic-repo`
- `usr/local/bin/get-linux-xanmod-edge-x64v3-from-chaotic-repo`
- `usr/local/bin/get-linux-xanmod-lts-from-chaotic-repo`
- `usr/local/bin/remove-chaotic-repo-from-pacman.conf`
- `usr/local/bin/remove-nemesis-repo-from-pacman.conf`
- `usr/local/bin/toggle-chaotic-repo`
- `usr/local/bin/skel`
- `usr/local/bin/velo`
- `usr/local/bin/get-nemesis` (also covers `get-arcolinux-nemesis` symlink)
- `usr/local/bin/get-flexi`
- `usr/local/bin/use`
- `usr/local/bin/remove-debug`
- `usr/local/bin/remove-socials`
- `usr/local/bin/add-virtualbox-guest-utils`
- `usr/local/bin/get-chadwm`
- `usr/local/bin/get-sddm-simplicity`
- `usr/local/bin/var`
- `usr/local/bin/fix-sddm-conf`
- `usr/local/bin/sysinfo`
- `usr/local/bin/sysinfo-retro`
- `usr/local/bin/fetch`
- `usr/local/bin/hfetch`
- `usr/local/bin/sfetch`
- `usr/local/bin/pci-latency`
- `CHANGELOG.md`
- `TODO.md` (new stub)
- `IDEAS.md` (new stub)

---

## 2026.05.18

**What Changed**
Added `kiro-verify` — a post-install verification script that checks all configuration settings shipped by this package are actually applied at runtime and scans logs for errors.

**Technical Details**
The script parses `/etc/sysctl.d/99-kiro-optimizations.conf` dynamically (no hardcoded key list) to compare expected vs live values via `sysctl -n`. Additional checks cover: all 34 config files are installed, ZRAM is active with zstd compression, IO schedulers match device type (NVMe→none, SSD→bfq, HDD→mq-deadline), THP settings in `/sys/kernel/mm/`, blacklisted modules not loaded, no failed systemd units, and a journal/udev/dmesg error scan. Outputs PASS/FAIL/WARN/SKIP per check with a final summary, exits 1 on any FAIL. sysctl params missing from the running kernel produce WARN rather than FAIL.

**Files Modified**
- `usr/local/bin/kiro-verify` (new)
- `CHANGELOG.md`

---

## 2026.05.01

**What Changed**
Added CLAUDE.md with architecture overview for Claude Code sessions.

**Technical Details**
Documents the shared library pattern, script conventions, config file map, and current improvement phase status so future sessions don't need to rediscover structure.

**Files Modified**
- `CLAUDE.md` (new)

---

## 2026.04.20

**What Changed**
Phase 1 code quality overhaul: created unified shared library, enabled strict error handling, fixed variable quoting across critical scripts, and standardized logging.

**Technical Details**
- Created `usr/local/lib/kiro-common.sh` (1000+ lines, 80+ functions) consolidating `arcolinux-nemesis/common/common.sh` and EDU-specific utilities into 14 sections
- Removed empty `edu-common.sh` wrapper; all scripts now source `kiro-common.sh` directly
- Enabled `set -Euo pipefail` in all main scripts (previously commented out or absent)
- Fixed 20+ unquoted variable expansions in critical scripts (`edu-fix-pacman-conf`, `get-linux-kiro`, `setup-edu.sh`, `edu-fix-pacman-databases-and-keys`)
- Replaced bare `echo` calls with `log_*` functions throughout
- Added `confirm_destructive_operation()` guards to destructive pacman/key operations
- Added trap-based tmpfile cleanup in repo management scripts
- Replaced hardcoded connectivity checks with `check_connectivity()` library call

**Files Modified**
- `usr/local/lib/kiro-common.sh` (new)
- `usr/local/bin/edu-fix-pacman-conf`
- `usr/local/bin/edu-fix-pacman-databases-and-keys`
- `usr/local/bin/get-linux-kiro`
- `usr/local/bin/add-kiro`
- `usr/local/bin/add-chaotic_repo-to-pacman.conf`
- `usr/local/bin/add-nemesis_repo-to-pacman.conf`
- `usr/local/bin/pac`
- `usr/local/bin/get-me-started`
- `setup-edu.sh`
- `up.sh`

---

## 2026.04.19

**What Changed**
Initial repository setup with system configuration files and utility scripts for Kiro/ArcoLinux desktops.

**Technical Details**
Established the `usr/local/bin/` + `usr/local/lib/` + `etc/` directory tree mirroring the live system layout. Populated with kernel parameter tuning (`sysctl.d`), udev hardware rules, systemd drop-ins, modprobe options, and 40+ utility scripts for pacman, kernel variants, DE fetching, and system info.

**Files Modified**
- Initial commit of all files
