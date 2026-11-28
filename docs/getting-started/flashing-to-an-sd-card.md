---
hide:
  - toc
---

# Run from an SD Card

Armada runs from an SD card, so Android stays on your handheld and you can
switch between them at any time. Setup takes five steps.

<div class="armada-steps" markdown>

1. [**Download** *On your PC*](#download)
2. [**Flash the SD card** *On your PC*](#flash)
3. [**Install the boot menu** *In Android*](#boot-menu)
4. [**Start Armada** *In the boot menu*](#start)
5. [**Set up Steam** *In Armada*](#steam)

</div>

**You'll need** a [supported handheld](../devices/supported-devices.md), a
64 GB or larger SD card (A2 recommended), and a PC with an SD card reader.

## Download { #download .armada-step }

Download the latest `armada-YYYYMMDD.img.gz` from the
[Downloads page](../downloads/index.md). The same image works on every
supported handheld.

## Flash the SD card { #flash .armada-step }

1. Insert your SD card into your PC.
2. Open [Balena Etcher](https://www.balena.io/etcher/) or
   [Raspberry Pi Imager](https://www.raspberrypi.com/software/) and choose the
   image you downloaded.
3. Choose your SD card and start flashing. This erases the card.

## Install the boot menu { #boot-menu .armada-step }

This installs OpenABL, a boot menu that lets you pick Android or Armada when
your handheld starts. You only do this once.

!!! warning "Check your handheld's SoC first"

    Look up your handheld in [Supported Devices](../devices/supported-devices.md)
    and note its SoC, such as `SM8550`. You'll use the folder with that name.
    Flashing the wrong one can soft brick your handheld, leaving it unable to
    start until it's restored using a PC.

1. Put the SD card in your handheld and start Android.
2. Copy the `openabl` folder from the SD card to the top level of your
   handheld's internal storage.
3. Open **Run script as Root**:
    - **AYN:** **Settings** > **Odin Settings** or **Thor Settings**, near the
      bottom
    - **Retroid / MANGMI:** **Settings** > **Handheld Settings** > **Advanced**
    - **AYANEO / KONKR:** **AYASettings** > **Device**
4. Run `backup_abl.sh` from your SoC's folder, for example `openabl/SM8550`.
    - *Recommended:* copy the two files it saves in that folder, `abl_a.img`
      and `abl_b.img`, to your PC.
5. Run `flash_abl.sh` from the same folder.

## Start Armada { #start .armada-step }

1. Power off your handheld, then hold **VOL-** while powering it on. On the
   AYANEO Pocket DMG, hold the `...` button instead.
2. In the boot menu, use **VOL-** and **VOL+** to move and **POWER** to select:
    - Set **Device model** to your handheld.
    - Set **Boot mode** to **Linux**.
    - Select **Start**.

    ![The OpenABL boot menu with Boot mode set to Linux](../assets/images/getting-started/abl-switch-boot-mode.jpg){ width="600" }

The menu remembers your choices, so Armada starts on its own from now on.

??? tip "Retroid Pocket 5 or Flip 2 screen stays black?"

    These handhelds shipped with two different screens. Open the boot menu
    again and choose the **Visionox** version of your model.

## Set up Steam { #steam .armada-step }

When Steam appears, follow the setup to choose your language and
connect to Wi-Fi, then sign in.

**You're done.** Armada is running from your SD card.

## What's next

- [Install to internal storage](./install-to-internal-storage.md)
- [Keep Armada up to date](./updating.md)
- [Learn your way around Armada](../using-armada/index.md)
