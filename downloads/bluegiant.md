---
title: "BlueGiant – Novation Supernova II synthesizer emulator (VST, AU, CLAP, LV2)"
description: "BlueGiant runs the original firmware of the Novation Supernova II as a free VST2, VST3, AU, CLAP and LV2 synthesizer plugin for Windows, macOS and Linux."
image: /images/products/bluegiant.jpg
layout: default
permalink: /downloads/bluegiant
performance_test: BlueGiantPerformanceTest
software_name: BlueGiant
products:
  - id: BlueGiant
  - id: BlueGiantFX
    label: BlueGiantFX (effect version)
---

# BlueGiant: a Novation Supernova II emulator

BlueGiant emulates the **Novation Supernova II** at the hardware level. It runs the synth's original firmware on an emulated microcontroller and nine Motorola DSP56300 chips, six of them for the 24 voices, so the programs, performances, arpeggiator and effects are those of the Supernova II.

<img class="ui-screenshot" src="/images/products/bluegiant.jpg" alt="BlueGiant user interface">

<a id="emulator-downloads-links"></a>

## <span class="inline-icon inline-icon-download" aria-hidden="true"></span>Download BlueGiant
{: #download}

{% include plugin-manager-callout.html heading="Install it with the TUS Plugin Manager" text=false tagline=true %}

{% include emulator-downloads.html %}

The [Installation Guide](/docs/installation-guide) explains where the plugin and the ROM go.

**For further information, resources, discussion, and support of our plugins including the absolute latest beta versions (including the most current features and fixes) please visit our [Discord](https://discord.com/invite/WJ9cxySnsM).**

{% comment %}
TODO: demo videos, in the layout of the 88EmuPlayer page:
## Demo Videos
<div class="demo-video-grid">
  <iframe ...></iframe>
</div>
{% endcomment %}

## Usage Guide

BlueGiant is an instrument plugin: load it on an instrument track and play it over MIDI. BlueGiantFX is the same synth as an effect plugin, for routing audio into its inputs, for example as the vocoder's modulator.

- **Programs and performances:** the Prog/Perf button switches between them, as on the hardware. A performance plays up to eight parts, each with its own program and arpeggiator, and loading one also loads the programs of its parts.
- **Patches:** programs, performances and drum maps, the factory banks included, are browsed and organised in the [Patch Manager](/docs/patch-manager). It also imports performance banks and complete backups.
- **Solo:** the Solo buttons below the mixer play a single oscillator, ring modulator or the noise, with its settings unchanged.
- **Demo:** the factory demo songs can be started from the plugin.
- **ROMs:** if more than one ROM is found, the ROM name at the top of the window becomes a list to switch between them, for example from a Supernova II to a Nova II. The selection is saved with the project.
- **Skins:** right-click anywhere in the plugin to export the current skin and make your own, see the [Skinning Guide](/docs/rmlui-skinning).

## Performance test

{% include os-downloads.html product=page.performance_test %}

Find out whether your computer is fast enough before you install. Unpack the performance test, put the ROM into the same folder and run it. It plays the factory demo, renders it to a `.wav` file and reports how fast your computer renders it compared to real time.

## Asking for help

Please read our Support Guide which can be found [HERE](/docs/support-guide) to find out how and where to get support and assistance for our emulators.

> PRO TIP: To avoid frustration, confusion, and running afoul of the rules, it is essential for all users to read our [FAQ](/docs/faqs) and the Pinned Messages in the various support channels in the Discord; answers to most of the common questions will be found in those locations.

### Notes about ROM/Firmware

BlueGiant needs the firmware of a Supernova II: a 1 MiB ROM image, a 1.5 MiB dump of the flash memory, or an operating system update as a `.mid` file. The Supernova II Rack is the main model; Supernova II keyboard and Nova II firmware are recognised as well. The plugin recognises the files by their content, so they can have any name. Where to put the files is in the [Installation Guide](/docs/installation-guide#roms).

Our emulator(s) work by executing the original code (ROM/firmware) of the device it is emulating; it is not capable of generating audio on its own. Our emulators are intended for use only by legitimate owners of the hardware. As such, owners of these units typically have access to such files through the manufacturer for users entitled to do so, usually in the form of installation packages or OS system updates. We cannot legally provide you with this ROM/firmware as part of the emulator nor provide any assistance nor accept any responsibility or liability for any illegal usage of these emulators. Per our **#rules** published on our Discord server, no discussion of how to acquire ROM/Firmware will be tolerated in our community and may result in a ban.

## Important Notice

BlueGiant is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License, version 3, as published by the Free Software Foundation. It is distributed in the hope that it will be useful, but **without any warranty**, without even the implied warranty of merchantability or fitness for a particular purpose. The GPL entitles you to the complete corresponding [source code](https://github.com/dsp56300/gearmulator).

It is the sole responsibility of the user to operate this emulator within the bounds of all applicable laws. Using it with ROM images you are not legally entitled to own is forbidden by copyright law. If you are not legally entitled to use it, please stop using it. This package contains no ROM images.

Novation and the Novation product names in this document are trademarks of Focusrite Audio Engineering Ltd. BlueGiant is an independent project and is not affiliated with, sponsored by or endorsed by Novation.
