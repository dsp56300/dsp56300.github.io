---
title: "Triplex – Roland SRV-330, SDE-330 and SDX-330 emulators (VST, AU, CLAP, LV2)"
description: "Triplex runs the original firmware of the Roland SRV-330, SDE-330 and SDX-330 as three free VST2, VST3, AU, CLAP and LV2 plugins for Windows, macOS and Linux."
image: /images/products/triplex.jpg
layout: default
permalink: /downloads/triplex
software_name: Triplex
products:
  - id: Triplex-R-330
    hardware: Roland SRV-330
  - id: Triplex-D-330
    hardware: Roland SDE-330
  - id: Triplex-X-330
    hardware: Roland SDX-330
---

# Triplex – Roland SRV-330, SDE-330 and SDX-330 emulators

Triplex is an accurate emulation plugin of the **Roland SRV-330**, **SDE-330** and **SDX-330** effect units, regarded as some of the best sounding reverb, delay and chorus units that Roland ever produced. Put it on vocals, piano, guitar, drums, synths or more, we love every preset in those units and we hope you'll do too.

<img class="ui-screenshot" src="/images/products/triplex.jpg" alt="Triplex user interface">

<ul class="device-icons">
  <li><img src="/images/pages/triplex/triplex-r-330.webp" width="320" height="320" alt=""><strong>Triplex-R-330</strong><span>Roland SRV-330 Dimensional Space Reverb</span></li>
  <li><img src="/images/pages/triplex/triplex-d-330.webp" width="320" height="320" alt=""><strong>Triplex-D-330</strong><span>Roland SDE-330 Dimensional Space Delay</span></li>
  <li><img src="/images/pages/triplex/triplex-x-330.webp" width="320" height="320" alt=""><strong>Triplex-X-330</strong><span>Roland SDX-330 Dimensional Expander</span></li>
</ul>

The plugin **sounds exactly like the real hardware**, since it runs the original firmware and DSP code, but with all the modern conveniences of a modern DAW plugin, like a graphical editor, easy patch browsing and total recall.

<a id="emulator-downloads-links"></a>

## <span class="inline-icon inline-icon-download" aria-hidden="true"></span>Download Triplex
{: #download}

{% include plugin-manager-callout.html heading="Install it with the TUS Plugin Manager" text=false tagline=true %}

{% include emulator-downloads.html %}

The [Installation Guide](/docs/installation-guide) explains where the plugins and the ROMs go.

**For further information, resources, discussion, and support of our plugins including the absolute latest beta versions (including the most current features and fixes) please visit our [Discord](https://discord.com/invite/WJ9cxySnsM).**

{% comment %}
TODO: demo videos, in the layout of the 88EmuPlayer page:
## Demo Videos
<div class="demo-video-grid">
  <iframe ...></iframe>
</div>
{% endcomment %}

## How it works
{: #how-it-works}

{% include csp-chip.html product="Triplex" units="The SDE-330 and SDX-330 have one each, the SRV-330 has two." cpu="NEC V55PI" %}

## Usage Guide

The Triplex plugins are effect plugins: insert them on a track or a send in your DAW. They take a stereo input, and a mono one too, played as dual mono.

- **Patches:** each unit's patches are browsed and organised in the [Patch Manager](/docs/patch-manager), which also imports and exports them as `.syx` files.
- **Tempo sync:** delay and pre-delay times and the chorus and LFO rates can follow the tempo of your DAW. The note next to the knob picks a division; turning the knob lets the time run free again. The choice is saved with the project. On the Triplex-D-330, the taps with a note of the unit's own keep following its Tempo Source.
- **Playback:** every playback starts from silence, without the reverb and delay tails of what played before. Stop, seek and loop leave the tails ringing. This can be turned off per instance in the DSP & Audio settings.
- **Skins:** right-click anywhere in the plugin to export the current skin and make your own, see the [Skinning Guide](/docs/rmlui-skinning).

## Asking for help

Please read our Support Guide which can be found [HERE](/docs/support-guide) to find out how and where to get support and assistance for our emulators.

> PRO TIP: To avoid frustration, confusion, and running afoul of the rules, it is essential for all users to read our [FAQ](/docs/faqs) and the Pinned Messages in the various support channels in the Discord; answers to most of the common questions will be found in those locations.

### Notes about ROM/Firmware

Each plugin needs the firmware ROM of its own unit, a 512 KiB `.bin` file. Where to put it is in the [Installation Guide](/docs/installation-guide#roms).

Our emulator(s) work by executing the original code (ROM/firmware) of the device it is emulating; it is not capable of generating audio on its own. Our emulators are intended for use only by legitimate owners of the hardware. As such, owners of these units typically have access to such files through the manufacturer for users entitled to do so, usually in the form of installation packages or OS system updates. We cannot legally provide you with this ROM/firmware as part of the emulator nor provide any assistance nor accept any responsibility or liability for any illegal usage of these emulators. Per our **#rules** published on our Discord server, no discussion of how to acquire ROM/Firmware will be tolerated in our community and may result in a ban.

## Important Notice

The Triplex plugins are free software: you can redistribute them and/or modify them under the terms of the GNU General Public License, version 3, as published by the Free Software Foundation. They are distributed in the hope that they will be useful, but **without any warranty**, without even the implied warranty of merchantability or fitness for a particular purpose. The GPL entitles you to the complete corresponding [source code](https://github.com/dsp56300/gearmulator).

It is the sole responsibility of the user to operate this emulator within the bounds of all applicable laws. Using it with ROM images you are not legally entitled to own is forbidden by copyright law. If you are not legally entitled to use it, please stop using it. This package contains no ROM images.

Roland and the Roland product names in this document are trademarks of Roland Corporation. Triplex is an independent project and is not affiliated with, sponsored by or endorsed by Roland.
