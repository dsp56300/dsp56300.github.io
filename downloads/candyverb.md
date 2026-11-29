---
title: "CandyVerb – Roland DEP-5 effects processor emulator (VST, AU, CLAP, LV2)"
description: "CandyVerb runs the original firmware of the Roland DEP-5 Digital Effects Processor as a free VST2, VST3, AU, CLAP and LV2 plugin for Windows, macOS and Linux."
image: /images/products/candyverb.jpg
layout: default
permalink: /downloads/candyverb
software_name: CandyVerb
products:
  - id: CandyVerb
---

# CandyVerb: a Roland DEP-5 effects processor emulator

CandyVerb is an accurate emulation plugin of the **Roland DEP-5 Digital Effects Processor**, a classic reverb/chorus rack unit from 1986. With its lush modulated reverbs on synths, over the top gated reverb on drums, wide and sweet chorus sounds on guitars, it shaped many 80s records and we hope you'll love its sound and easy to use controls. And what's there not to love about those candy-colored knobs?

<img class="ui-screenshot" src="/images/products/candyverb.jpg" alt="CandyVerb user interface">

The plugin **sounds exactly like the real hardware**, since it runs the original firmware and DSP code, but with all the modern conveniences of a modern DAW plugin, like a graphical editor, easy patch browsing and total recall.

<a id="emulator-downloads-links"></a>

## <span class="inline-icon inline-icon-download" aria-hidden="true"></span>Download CandyVerb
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

<div class="analog-row analog-row-flip">
  <div class="analog-path-text">
    <p>CandyVerb emulates the DEP-5 down to the analog and digital level. It runs the original firmware running on the MCS-96 CPU and emulates the custom reverb (MB87126) and chorus (MB654119) DSP chips. The emulation for both chips was done by decapping and analyzing them through microscope pictures.</p>
    <p>For preserve the original gritty and dark sound, the plugin also emulates the pre/de-emphasis stages, the successive approximation ADC and reconstruction filters, developed from SPICE simulation, audio measurement and lots of manual A/B audio comparisons.</p>
  </div>
  <figure class="analog-photo">
    <a href="/images/pages/candyverb/dep-5-board.webp"><img src="/images/pages/candyverb/dep-5-board.webp" width="1400" height="1156" loading="lazy" alt="The main board of a Roland DEP-5, with the PCM54 converter, the MB654119 chorus chip and the two firmware EPROMs"></a>
    <figcaption>The DEP-5 main board</figcaption>
  </figure>
</div>

<div class="csp-chip">
  <figure class="csp-chip-photo">
    <img src="/images/pages/mb87126/mb87126-chip.webp" width="600" height="515" loading="lazy" alt="A Roland MB87126A-006 chip, the version of the D-50">
  </figure>
  <div class="csp-chip-text">
    <p>The reverbs of the DEP-5 come from the <strong>Fujitsu MB87126</strong>, the same chip used in the <strong>Roland D-50</strong>. The DEP-5 and its sibling bring the gritty and lush reverb algorithms of the D-50 to your audio tracks.</p>
    <p>The chip runs a 160 steps program from an internal ROM, featuring a 28 bit accumulator, 4 sum result and DRAM read registers, a 24x12 bit multiplier and 64Kword of 24 bit external delay line DRAM.</p>
    <p>After fully reverse engineering it, we rewrote the MB87126 behavior into a native implementation, to give you better performance while keeping 100% accuracy to the original.</p>
  </div>
</div>
<figure class="chip-die">
  <a href="/images/pages/mb87126/mb87126-die.webp"><img src="/images/pages/mb87126/mb87126-die-1000.webp" width="1000" height="1000" loading="lazy" alt="The die of the Fujitsu MB87126, annotated: program ROM, parameter RAM, multiplier array, adder and accumulator, A/D converter logic and the pads around them"></a>
  <figcaption>The MB87126 die, annotated. Click for the full size.</figcaption>
</figure>

## Usage Guide

CandyVerb is an effect plugin: insert it on a track or a send in your DAW. It takes a stereo input, and a mono one too, played as dual mono.

- **Memories:** all 99 factory memories are available as programs. Memories 30 to 99 are not in the firmware ROM; the unit shipped with them in its memory, and they come from Roland's factory settings chart.
- **Tempo sync:** delay, pre-delay, gate time and chorus rate can follow the tempo of your DAW. Right-click the knob or click its note icon to choose a straight, dotted or triplet division. The selection appears below the knob and is saved with the preset; moving the knob returns to free timing.
- **Sound:** the plugin runs at the sample rate of your DAW, so the dry signal is not resampled and stays flat up to 20 kHz. Its latency is 32 samples.
- **Playback:** every playback starts from silence, without the reverb and delay tails of what played before. Stop, seek and loop leave the tails ringing. This can be turned off per instance in the DSP & Audio settings.
- **Skins:** right-click anywhere in the plugin to export the current skin and make your own, see the [Skinning Guide](/docs/rmlui-skinning).

## Asking for help

Please read our Support Guide which can be found [HERE](/docs/support-guide) to find out how and where to get support and assistance for our emulators.

> PRO TIP: To avoid frustration, confusion, and running afoul of the rules, it is essential for all users to read our [FAQ](/docs/faqs) and the Pinned Messages in the various support channels in the Discord; answers to most of the common questions will be found in those locations.

### Notes about ROM/Firmware

CandyVerb needs the DEP-5 firmware version 1.6: either one 32 KiB image, or the two 16 KiB EPROM dumps it is made of. The plugin recognises the files by their content, so they can have any name. Where to put them is in the [Installation Guide](/docs/installation-guide#roms).

Our emulator(s) work by executing the original code (ROM/firmware) of the device it is emulating; it is not capable of generating audio on its own. Our emulators are intended for use only by legitimate owners of the hardware. As such, owners of these units typically have access to such files through the manufacturer for users entitled to do so, usually in the form of installation packages or OS system updates. We cannot legally provide you with this ROM/firmware as part of the emulator nor provide any assistance nor accept any responsibility or liability for any illegal usage of these emulators. Per our **#rules** published on our Discord server, no discussion of how to acquire ROM/Firmware will be tolerated in our community and may result in a ban.

## Important Notice

CandyVerb is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License, version 3, as published by the Free Software Foundation. It is distributed in the hope that it will be useful, but **without any warranty**, without even the implied warranty of merchantability or fitness for a particular purpose. The GPL entitles you to the complete corresponding [source code](https://github.com/dsp56300/gearmulator).

It is the sole responsibility of the user to operate this emulator within the bounds of all applicable laws. Using it with ROM images you are not legally entitled to own is forbidden by copyright law. If you are not legally entitled to use it, please stop using it. This package contains no ROM images.

Roland and the Roland product names in this document are trademarks of Roland Corporation. CandyVerb is an independent project and is not affiliated with, sponsored by or endorsed by Roland.
