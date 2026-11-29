---
title: "Goldfinger – Waldorf Q synthesizer emulator (VST, AU, CLAP, LV2)"
description: "Goldfinger runs the original firmware of the Waldorf Q as a free VST2, VST3, AU, CLAP and LV2 synthesizer plugin for Windows, macOS and Linux."
image: /images/products/goldfinger.jpg
layout: default
permalink: /downloads/goldfinger
performance_test: GoldfingerPerformanceTest
software_name: Goldfinger
products:
  - id: Goldfinger
  - id: GoldfingerFX
    label: GoldfingerFX (effect version)
---

# Goldfinger: a Waldorf Q emulator

Goldfinger emulates the **Waldorf Q** at the hardware level. It runs the synth's original firmware on an emulated microcontroller and its three Motorola DSP56362 chips, so the oscillators, filters, effects, step sequencer and Multi mode are those of the Q.

<img class="ui-screenshot" src="/images/products/goldfinger.jpg" alt="Goldfinger user interface">

<a id="emulator-downloads-links"></a>

## <span class="inline-icon inline-icon-download" aria-hidden="true"></span>Download Goldfinger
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

Goldfinger is an instrument plugin: load it on an instrument track and play it over MIDI. GoldfingerFX is the same synth as an effect plugin, for routing audio into the Q's external input.

- **Patches:** sounds, multis and drum maps are browsed and organised in the [Patch Manager](/docs/patch-manager). It also loads microQ single dumps, which the Q reads natively.
- **Multi mode:** the Multi page edits the parts of a multi. It is dimmed while Multi mode is off.
- **Xphorm:** while the Mod Wheel or Pressure moves, the sound blends toward a second sound. With Xphorm Map on, every knob the Q blends shows a green pointer at its target value, which you can drag. The second sound is saved with the preset and the project.
- **Step sequencer:** pick each step's note from a list or have it learn the next note you play. The sequencer can follow the transport and tempo of your DAW.
- **External input:** the plugin's audio input reaches the Q. Set the Noise source to Ext L or Ext R, use the Mix In, or feed the vocoder.
- **Look:** the skin comes in four colour schemes, chosen on the Skin settings page: the yellow Q, the blue Q, the red Q+ and the Phoenix edition.
- **Skins:** right-click anywhere in the plugin to export the current skin and make your own, see the [Skinning Guide](/docs/rmlui-skinning).

## Performance test

{% include os-downloads.html product=page.performance_test %}

Find out whether your computer is fast enough before you install. Unpack the performance test, put the ROM files into the same folder and run it. It boots the Q, plays its factory demo and renders it to a `.wav` file.

## Asking for help

Please read our Support Guide which can be found [HERE](/docs/support-guide) to find out how and where to get support and assistance for our emulators.

> PRO TIP: To avoid frustration, confusion, and running afoul of the rules, it is essential for all users to read our [FAQ](/docs/faqs) and the Pinned Messages in the various support channels in the Discord; answers to most of the common questions will be found in those locations.

### Notes about ROM/Firmware

Goldfinger needs the boot ROM and the operating system of the Waldorf Q. It accepts them as the `.mid` update files Waldorf published, for example `boot-102.mid` with `qos_302.mid`, as `.bin` dumps of the two, or as one 512 KiB flash image. The operating system of the Q+ (3.54) does not start with the boot ROM of a Q. Where to put the files is in the [Installation Guide](/docs/installation-guide#roms).

Our emulator(s) work by executing the original code (ROM/firmware) of the device it is emulating; it is not capable of generating audio on its own. Our emulators are intended for use only by legitimate owners of the hardware. As such, owners of these units typically have access to such files through the manufacturer for users entitled to do so, usually in the form of installation packages or OS system updates. We cannot legally provide you with this ROM/firmware as part of the emulator nor provide any assistance nor accept any responsibility or liability for any illegal usage of these emulators. Per our **#rules** published on our Discord server, no discussion of how to acquire ROM/Firmware will be tolerated in our community and may result in a ban.

## Important Notice

Goldfinger is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License, version 3, as published by the Free Software Foundation. It is distributed in the hope that it will be useful, but **without any warranty**, without even the implied warranty of merchantability or fitness for a particular purpose. The GPL entitles you to the complete corresponding [source code](https://github.com/dsp56300/gearmulator).

It is the sole responsibility of the user to operate this emulator within the bounds of all applicable laws. Using it with ROM images you are not legally entitled to own is forbidden by copyright law. If you are not legally entitled to use it, please stop using it. This package contains no ROM images.

Waldorf and the Waldorf product names in this document are trademarks of Waldorf Music GmbH. Goldfinger is an independent project and is not affiliated with, sponsored by or endorsed by Waldorf.
