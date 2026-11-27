---
title: "Osirus – Access Virus A, B and C emulator (VST, AU, CLAP, LV2)"
description: "Osirus runs the original firmware of the Access Virus A, B and C as a free VST2, VST3, AU, CLAP and LV2 synthesizer plugin for Windows, macOS and Linux."
image: /images/products/osirus.jpg
layout: default
permalink: /downloads/osirus
performance_test: OsirusTestConsole
software_name: Osirus
products:
  - id: Osirus
  - id: OsirusFX
    label: OsirusFX (effect version)
---

# Osirus: an Access Virus A, B and C emulator

Osirus emulates the **Access Virus A, B and C** at the hardware level. It runs the synth's original firmware on an emulated Motorola DSP56300, so the sound, the presets and the effects are those of the Virus.

<img class="ui-screenshot" src="/images/products/osirus.jpg" alt="Osirus user interface">

<a id="emulator-downloads-links"></a>

## <span class="inline-icon inline-icon-download" aria-hidden="true"></span>Download Osirus
{: #download}

{% include plugin-manager-callout.html heading="Install it with the TUS Plugin Manager" text=false tagline=true %}

{% include emulator-downloads.html %}

The [Installation Guide](/docs/installation-guide) explains where the plugin and the ROM go.

**For further information, resources, discussion, and support of our plugins including the absolute latest beta versions (including the most current features and fixes) please visit our [Discord](https://discord.com/invite/WJ9cxySnsM).**

## Usage Guide

Osirus is an instrument plugin: load it on an instrument track and play it over MIDI. OsirusFX is the same synth as an effect plugin, for running audio through it.

- **Presets:** the factory banks, your own preset dumps (`.syx`, `.mid`), Virus OS update files and SoundDiver libraries are browsed and organised in the [Patch Manager](/docs/patch-manager), which opens with the **Presets** button.
- **MIDI Learn:** any knob can be assigned to a controller of your keyboard, see the [MIDI Learn guide](/docs/midi-learn).
- **Skins:** right-click anywhere in the plugin to export the current skin and make your own, see the [Skinning Guide](/docs/rmlui-skinning).
- **Odd volume or sound changes from your keyboard?** The hardware maps MIDI controllers to sound parameters, and keyboards that send MPE controllers trigger them. Turn MPE off on the keyboard, or filter those messages in your DAW.

## Performance test

{% include os-downloads.html product=page.performance_test %}

Find out whether your computer is fast enough before you install. Unpack it, put the ROM into the same folder and run the `.bat` file (Windows) or the `.sh` file (macOS, Linux). The Virus C runs at 136 MHz and needs a result of 136 MIPS or more, the Virus B 108 MIPS and the Virus A 72 MIPS.

## Asking for help

Please read our Support Guide which can be found [HERE](/docs/support-guide) to find out how and where to get support and assistance for our emulators.

> PRO TIP: To avoid frustration, confusion, and running afoul of the rules, it is essential for all users to read our [FAQ](/docs/faqs) and the Pinned Messages in the various support channels in the Discord; answers to most of the common questions will be found in those locations.

### Notes about ROM/Firmware

Osirus needs the firmware of a Virus A, B or C. A Virus OS update as a `.mid` file works too; the factory presets are taken from it. We support the final firmware release of each synthesizer; other versions may or may not work. Where to put the ROM is in the [Installation Guide](/docs/installation-guide#roms).

Our emulator(s) work by executing the original code (ROM/firmware) of the device it is emulating; it is not capable of generating audio on its own. Our emulators are intended for use only by legitimate owners of the hardware. As such, owners of these units typically have access to such files through the manufacturer for users entitled to do so, usually in the form of installation packages or OS system updates. We cannot legally provide you with this ROM/firmware as part of the emulator nor provide any assistance nor accept any responsibility or liability for any illegal usage of these emulators. Per our **#rules** published on our Discord server, no discussion of how to acquire ROM/Firmware will be tolerated in our community and may result in a ban.

## Important Notice

Osirus is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License, version 3, as published by the Free Software Foundation. It is distributed in the hope that it will be useful, but **without any warranty**, without even the implied warranty of merchantability or fitness for a particular purpose. The GPL entitles you to the complete corresponding [source code](https://github.com/dsp56300/gearmulator).

It is the sole responsibility of the user to operate this emulator within the bounds of all applicable laws. Using it with ROM images you are not legally entitled to own is forbidden by copyright law. If you are not legally entitled to use it, please stop using it. This package contains no ROM images.

Access and Virus are trademarks of Access Music Electronics GmbH. Osirus is an independent project and is not affiliated with, sponsored by or endorsed by Access Music Electronics.
