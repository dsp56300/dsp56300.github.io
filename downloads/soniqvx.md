---
title: "SoniqVX – free Ensoniq VFX and SD-1 synth emulator (VST, AU, CLAP)"
description: "The most accurate free Ensoniq VFX, VFX-SD and SD-1 emulation: the original firmware, Transwaves, filters and effects, with a voice editor and the Patch Manager. VST3, AU, CLAP, LV2."
image: /images/products/soniqvx.jpg
redirect_from:
  - /downloads/vfx
  - /downloads/sd-1
layout: default
permalink: /downloads/soniqvx
software_name: SoniqVX
products:
  - id: SoniqVX
---

# SoniqVX – Ensoniq VFX and SD-1 emulator

SoniqVX emulates the **Ensoniq VFX** family at the hardware level: the VFX, the VFX-SD and the SD-1 in its 21 and 32 voice versions. It runs the synth's original operating system on an emulated CPU, together with the OTIS sample playback chip and the ESP effects processor, so the Transwaves, the six-voice programs, the filters and the effects are those of the hardware.

<img class="ui-screenshot" src="/images/products/soniqvx.jpg" alt="SoniqVX user interface">

<a id="emulator-downloads-links"></a>

## <span class="inline-icon inline-icon-download" aria-hidden="true"></span>Download SoniqVX
{: #download}

{% include plugin-manager-callout.html text=false tagline=true %}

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

SoniqVX is an instrument plugin: load it on an instrument track and play it over MIDI.

- **Main page:** the display and its soft buttons work as on the hardware, next to the global volume, tuning and bend range, the program controls and the effect of the current program.
- **Voices:** a program has up to six voices, each with a tab at the top showing its wave. Click a tab to edit the voice: wave, filters, output, LFO, mod mixer and the three envelopes, whose points can be dragged. A double click on a voice's switch solos it, shift-click adds a voice to the edit, and dragging a tab onto another copies its voice.
- **Patch Select:** the Left, Right and Both keys pick the voices that play, as on the hardware. Right-click a key to latch it and edit its voice mask.
- **Patches:** programs, the factory ones included, are browsed and organised in the Browser tab, the [Patch Manager](/docs/patch-manager). It imports SysEx program dumps and reads the programs on Ensoniq floppy disk images.
- **ROMs:** if more than one ROM is found, the ROM name in the footer becomes a list to switch between them, for example from a VFX-SD to an SD-1/32. The selection is saved with the project. With SD-1 firmware the panel takes the red SD-1 finish.
- **Skins:** right-click anywhere in the plugin to export the current skin and make your own, see the [Skinning Guide](/docs/rmlui-skinning).

## Asking for help

Please read our Support Guide which can be found [HERE](/docs/support-guide) to find out how and where to get support and assistance for our emulators.

> PRO TIP: To avoid frustration, confusion, and running afoul of the rules, it is essential for all users to read our [FAQ](/docs/faqs) and the Pinned Messages in the various support channels in the Discord; answers to most of the common questions will be found in those locations.

### Notes about ROM/Firmware

SoniqVX needs the ROMs of a VFX, VFX-SD, SD-1 or SD-1/32: the operating system as a hi and lo pair, and the wave ROMs u34, u35 and u36, plus u37 and u38 for an SD-1. The plugin recognises the files by their content, so they can have any name. These versions are supported:

| Model | Operating system |
|---|---|
| VFX | 2.10b, 2.30 |
| VFX-SD | 1.33, 2.00 |
| SD-1 | 3.00b |
| SD-1/32 | 4.02, 4.10 |

Where to put the files is in the [Installation Guide](/docs/installation-guide#roms).

Our emulator(s) work by executing the original code (ROM/firmware) of the device it is emulating; it is not capable of generating audio on its own. Our emulators are intended for use only by legitimate owners of the hardware. As such, owners of these units typically have access to such files through the manufacturer for users entitled to do so, usually in the form of installation packages or OS system updates. We cannot legally provide you with this ROM/firmware as part of the emulator nor provide any assistance nor accept any responsibility or liability for any illegal usage of these emulators. Per our **#rules** published on our Discord server, no discussion of how to acquire ROM/Firmware will be tolerated in our community and may result in a ban.

## Important Notice

SoniqVX is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License, version 3, as published by the Free Software Foundation. It is distributed in the hope that it will be useful, but **without any warranty**, without even the implied warranty of merchantability or fitness for a particular purpose. The GPL entitles you to the complete corresponding [source code](https://github.com/dsp56300/gearmulator).

It is the sole responsibility of the user to operate this emulator within the bounds of all applicable laws. Using it with ROM images you are not legally entitled to own is forbidden by copyright law. If you are not legally entitled to use it, please stop using it. This package contains no ROM images.

Ensoniq and the Ensoniq product names in this document are trademarks of their respective owners. SoniqVX is an independent project and is not affiliated with, sponsored by or endorsed by Ensoniq or its successors.
