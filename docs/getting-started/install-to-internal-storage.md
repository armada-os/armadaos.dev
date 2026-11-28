# Install to Internal Storage

Once Armada is running from the SD card, you can install it to your handheld's
internal storage so it boots without the card.

## Run the Installer

1. Open **Desktop Mode** and launch **Armada Installer** from the **System**
    menu.
2. Choose how much storage Android keeps. Armada uses the rest.

    !!! warning

        This erases all Android apps and data. Android itself stays
        installed.

    ??? note "Already have a Linux CFW installed?"

        The installer replaces it and reuses its space instead. Android isn't
        resized, so its apps and data are kept.

3. When the installer finishes, power off and remove the SD card.

## Boot from Internal Storage

Power on your handheld. The boot menu picks internal storage on its own. If
Armada doesn't start, hold **VOL-** while powering on to open the boot menu,
set **Boot source** to **Auto** or **Internal**, and select **Start**.

![The OpenABL boot menu with Boot source set to Auto](../assets/images/getting-started/abl-switch-boot-source.jpg){ width="600" }
