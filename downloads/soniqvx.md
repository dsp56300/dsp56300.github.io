---
title: "SoniqVX – free Ensoniq VFX and SD-1 synth plugin (VST, AU, CLAP)"
description: "The most accurate free Ensoniq VFX, VFX-SD and SD-1 emulation: the original firmware, Transwaves, filters and effects, with a full voice editor and patch manager. VST3, AU, CLAP, LV2."
image: /images/products/soniqvx.jpg
redirect_from:
  - /downloads/vfx
  - /downloads/vfx-sd
  - /downloads/sd1
  - /downloads/sd-1
layout: default
permalink: /downloads/soniqvx
software_name: SoniqVX
products:
  - id: SoniqVX
# Hidden until SoniqVXFX is released: add it here, and remove the comment tags in the Usage Guide
#  - id: SoniqVXFX
#    label: SoniqVXFX (effect version)
---

# SoniqVX – Ensoniq VFX and SD-1 synthesizer emulator

SoniqVX is an accurate emulation plugin of the **Ensoniq VFX** family: the VFX of 1989, the VFX-SD and the SD-1, in its 21 and 32 voice versions. It brings their Transwaves, layered six-voice programs and lush built-in effects to your DAW, without an ageing keyboard to keep alive.

<a href="/images/pages/soniqvx/soniqvx-voice.webp"><img class="ui-screenshot" src="/images/pages/soniqvx/soniqvx-voice.webp" width="2000" height="1134" alt="The voice editor of SoniqVX in its red SD-1 finish: wave, filters, output, LFO, mod mixer and the three envelopes of a voice"></a>

The plugin runs the synth's original operating system and effect programs on emulated chips, and adds what a DAW plugin should have: every parameter of a voice on one page, envelopes you can drag, easy patch browsing and total recall.

<img class="ui-screenshot" src="/images/products/soniqvx.jpg" width="800" height="454" loading="lazy" alt="The main page of SoniqVX in its VFX finish: the display with its soft buttons, the program controls and the effect">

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

## One plugin, four synths
{: #models}

The ROM you load decides which synth SoniqVX is. With several of them in the ROM folder, you can switch in the footer of the plugin.

| Model | Voices | Operating system |
|---|---|---|
| VFX | 21 | 2.10b, 2.30 |
| VFX-SD | 21 | 1.33, 2.00 |
| SD-1 | 21 | 3.00b |
| SD-1/32 | 32 | 4.02, 4.10 |

The SD-1 models also have a second bank of waves, in 16 bit.

## How it works
{: #how-it-works}

All the synths of the family share one board design, built around a **Motorola 68000** and two custom Ensoniq chips. SoniqVX emulates the whole board and runs the original operating system on it, so envelopes, modulation, voice allocation and the display come from Ensoniq's own code.

**OTIS (ES5505)** is the voice of the synth: it plays the waves from ROM, interpolates them, and gives each voice its filters and its stereo volume. A Transwave is a wave made of many single cycles, and the modulation moves the loop through them. OTIS runs 21 voices, or 32 at the higher clock of the SD-1/32, both at a sample rate of about 29.8 kHz, which is part of the character of these machines. By measuring the chip of an SD-1, we found that its volume control is much finer than the OTIS manual says, so fades and envelopes are as smooth as on the hardware.

**ESP (ES5510)** is the effects processor: a 24-bit DSP that runs programs of up to 160 instructions per sample, with external memory for its delays and reverbs. We examined its multiplier, accumulator and saturation on a real chip with thousands of test cases, because this is what decides how a reverb tail decays and how a distortion clips.

**SoniqVX runs the original effect programs on the emulated ESP.** A JIT recompiler turns them into native x86 or ARM code, to keep the CPU usage low.

## Usage Guide

SoniqVX is an instrument plugin: load it on an instrument track and play it over MIDI.

{% comment %} Hidden until SoniqVXFX is released
SoniqVXFX is the effect version: it plays its stereo input through the effect of the current program, and selecting a program changes the effect.
{% endcomment %}

- **Main page:** the display and its soft buttons work as on the hardware, next to the global volume, tuning and bend range, the program controls and the effect of the current program.
- **Pitch tables and drum maps:** choose Pitch Table or Drum Map in the program controls, and click the button again to edit the table. It takes the place of voices 5 and 6. Drum maps need an SD-1 ROM to play.
- **Voices:** a program has up to six voices, each with a tab at the top showing its wave. Click a tab to edit the voice: wave, filters, output, LFO, mod mixer and the three envelopes, whose points can be dragged. A double click on a voice's switch solos it, shift-click adds a voice to the edit, and dragging a tab onto another copies its voice.
- **Patch Select:** the Left, Right and Both keys pick the voices that play, as on the hardware. Right-click a key to latch it and edit its voice mask.
- **Patches:** programs, the factory ones included, are browsed and organised in the Browser tab, the [Patch Manager](/docs/patch-manager). It imports SysEx program dumps and reads the programs on Ensoniq floppy disk images.
- **ROMs:** if more than one ROM is found, the ROM name in the footer becomes a list to switch between them, for example from a VFX-SD to an SD-1/32. The selection is saved with the project. With SD-1 firmware the panel takes the red SD-1 finish.
- **Skins:** right-click anywhere in the plugin to export the current skin and make your own, see the [Skinning Guide](/docs/rmlui-skinning).

## Asking for help

Please read our Support Guide which can be found [HERE](/docs/support-guide) to find out how and where to get support and assistance for our emulators.

> PRO TIP: To avoid frustration, confusion, and running afoul of the rules, it is essential for all users to read our [FAQ](/docs/faqs) and the Pinned Messages in the various support channels in the Discord; answers to most of the common questions will be found in those locations.

### Notes about ROM/Firmware

SoniqVX needs the ROMs of a VFX, VFX-SD, SD-1 or SD-1/32: the operating system as a hi and lo pair, and the wave ROMs u34, u35 and u36, plus u37 and u38 for an SD-1. The plugin recognises the files by their content, so they can have any name. The supported versions are [listed above](#models). Where to put the files is in the [Installation Guide](/docs/installation-guide#roms).

Our emulator(s) work by executing the original code (ROM/firmware) of the device it is emulating; it is not capable of generating audio on its own. Our emulators are intended for use only by legitimate owners of the hardware. As such, owners of these units typically have access to such files through the manufacturer for users entitled to do so, usually in the form of installation packages or OS system updates. We cannot legally provide you with this ROM/firmware as part of the emulator nor provide any assistance nor accept any responsibility or liability for any illegal usage of these emulators. Per our **#rules** published on our Discord server, no discussion of how to acquire ROM/Firmware will be tolerated in our community and may result in a ban.

## Important Notice

SoniqVX is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License, version 3, as published by the Free Software Foundation. It is distributed in the hope that it will be useful, but **without any warranty**, without even the implied warranty of merchantability or fitness for a particular purpose. The GPL entitles you to the complete corresponding [source code](https://github.com/dsp56300/gearmulator).

It is the sole responsibility of the user to operate this emulator within the bounds of all applicable laws. Using it with ROM images you are not legally entitled to own is forbidden by copyright law. If you are not legally entitled to use it, please stop using it. This package contains no ROM images.

Ensoniq and the Ensoniq product names in this document are trademarks of their respective owners. SoniqVX is an independent project and is not affiliated with, sponsored by or endorsed by Ensoniq or its successors.

## Credits

Thanks to Christian Brunschen, the original developer of the MAME driver for these synths, and to the [MAME](https://www.mamedev.org/) team.
