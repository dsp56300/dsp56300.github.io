---
title: "OL-3S – Boss SE-70 multi-effects emulator (VST, AU, CLAP, LV2)"
description: "OL-3S runs the original firmware of the Boss SE-70 Super Effects Processor as a free VST2, VST3, AU, CLAP and LV2 plugin for Windows, macOS and Linux."
image: /images/products/ol-3s.jpg
redirect_from:
  - /downloads/ol3s
layout: default
permalink: /downloads/ol-3s
software_name: OL-3S
products:
  - id: OL-3S
---

# OL-3S: a Boss SE-70 multi-effects emulator

OL-3S is an accurate emulation plugin of the **Boss SE-70 Super Effects Processor**, a small half-rack effect unit packed with loads of different effects: lush reverb, choruses and phasers, powerful distortions, flexible pitch shifts, vocoder, guitar synths and more! There is a reason why many guitarist, like Scott Henderson, kept one of those until recently in their touring rack.

<img class="ui-screenshot" src="/images/products/ol-3s.jpg" alt="OL-3S user interface">

The plugin **sounds exactly like the real hardware**, since it runs the original firmware and DSP code, but with all the modern conveniences of a modern DAW plugin, like a graphical editor, easy patch browsing and total recall.

<a id="emulator-downloads-links"></a>

## <span class="inline-icon inline-icon-download" aria-hidden="true"></span>Download OL-3S
{: #download}

{% include plugin-manager-callout.html heading="Install it with the TUS Plugin Manager" text=false tagline=true %}

{% include emulator-downloads.html %}

The [Installation Guide](/docs/installation-guide) explains where the plugin and the ROM go.

**For further information, resources, discussion, and support of our plugins including the absolute latest beta versions (including the most current features and fixes) please visit our [Discord](https://discord.com/invite/WJ9cxySnsM).**

## Demo Videos

<div class="analog-row analog-row-flip">
  <div class="analog-path-text">
      <iframe width="560" height="315" src="https://www.youtube.com/embed/mck5hmMG3Lc" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
  </div>
  <div>
  <p>Featuring CandyVerb (reverb), OL-3S (distortion and guitar effects) and DigiSpace (piano reverb/delay).</p>
  </div>
</div>

## How it works
{: #how-it-works}

{% include csp-chip.html product="OL-3S" units="The SE-70 has one." cpu="Hitachi H8/500" %}

<div class="analog-path" id="analog-path">
  <div class="analog-row analog-row-flip">
    <div class="analog-path-text">
      <p>Before and after the CSP, the sound of the SE-70 goes through analog circuits, and OL-3S emulates that entire analog path too, distortion included. Unlike the CSP's programs, which are reproduced exactly, analog circuits can only be modelled, so OL-3S simulates them with an efficient digital DSP implementation.</p>
      <p>To do so, we analysed the circuit in SPICE and measured the parameters of the components that shape the sound most, the diodes and the VCA (in green below), with lab equipment. The model was then tuned and refined by ear against the unit, to sound as close as possible to the original.</p>
    </div>
    <figure class="analog-photo">
      <a href="/images/pages/ol-3s/se-70-board.webp"><img src="/images/pages/ol-3s/se-70-board.webp" width="1400" height="1050" loading="lazy" alt="The main board of a Boss SE-70, with the CSP, the H8/510 CPU and the analog circuits around them"></a>
      <figcaption>The SE-70 main board: the CSP and the CPU, with the analog circuits below them</figcaption>
    </figure>
  </div>
  {% include ol3s-analog-circuit.html %}
  <div class="analog-row analog-row-even">
    <figure class="analog-photo analog-photo-parts">
      <a href="/images/pages/ol-3s/analog-parts.webp"><img src="/images/pages/ol-3s/analog-parts.webp" width="1200" height="1096" loading="lazy" alt="Diodes, a transistor and the M5222 VCA from the SE-70 on test boards, in front of the opened unit"></a>
      <figcaption>The distortion diodes and the M5222 VCA on a test board, ready for measurement</figcaption>
    </figure>
    {% include ol3s-vca-chart.html %}
  </div>
</div>

## Usage Guide

OL-3S is an effect plugin: insert it on a track or a send in your DAW. It takes a stereo input, and a mono one too, played as dual mono.

- **Patches:** the firmware's patches are browsed and organised in the [Patch Manager](/docs/patch-manager).
- **Editing:** parameter edits go through the firmware's own parameter handler, as on the unit, so they do not mute the effect, and the firmware display stays in sync with them.
- **Sound:** the dry signal and the analog input and output paths run at the sample rate of your DAW, while the effects keep each algorithm's original 32 or 48 kHz clock.
- **Playback:** every playback starts from silence, without the reverb and delay tails of what played before. Stop, seek and loop leave the tails ringing. This can be turned off per instance in the DSP & Audio settings.
- **Skins:** right-click anywhere in the plugin to export the current skin and make your own, see the [Skinning Guide](/docs/rmlui-skinning).

## Asking for help

Please read our Support Guide which can be found [HERE](/docs/support-guide) to find out how and where to get support and assistance for our emulators.

> PRO TIP: To avoid frustration, confusion, and running afoul of the rules, it is essential for all users to read our [FAQ](/docs/faqs) and the Pinned Messages in the various support channels in the Discord; answers to most of the common questions will be found in those locations.

### Notes about ROM/Firmware

OL-3S needs the firmware ROM of the SE-70; versions 1.01 and 1.03 are supported. Where to put it is in the [Installation Guide](/docs/installation-guide#roms).

Our emulator(s) work by executing the original code (ROM/firmware) of the device it is emulating; it is not capable of generating audio on its own. Our emulators are intended for use only by legitimate owners of the hardware. As such, owners of these units typically have access to such files through the manufacturer for users entitled to do so, usually in the form of installation packages or OS system updates. We cannot legally provide you with this ROM/firmware as part of the emulator nor provide any assistance nor accept any responsibility or liability for any illegal usage of these emulators. Per our **#rules** published on our Discord server, no discussion of how to acquire ROM/Firmware will be tolerated in our community and may result in a ban.

## Important Notice

OL-3S is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License, version 3, as published by the Free Software Foundation. It is distributed in the hope that it will be useful, but **without any warranty**, without even the implied warranty of merchantability or fitness for a particular purpose. The GPL entitles you to the complete corresponding [source code](https://github.com/dsp56300/gearmulator).

It is the sole responsibility of the user to operate this emulator within the bounds of all applicable laws. Using it with ROM images you are not legally entitled to own is forbidden by copyright law. If you are not legally entitled to use it, please stop using it. This package contains no ROM images.

Boss, Roland and the product names in this document are trademarks of Roland Corporation. OL-3S is an independent project and is not affiliated with, sponsored by or endorsed by Roland.
