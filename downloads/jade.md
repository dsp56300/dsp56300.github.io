---
title: "Jade – free Roland JD-990 synth emulator (VST, AU, CLAP)"
description: "The most accurate free Roland JD-990 emulation: the original firmware, waveforms, filters and effects, with SR-JV80 expansion boards and a full patch editor. VST3, AU, CLAP, LV2."
image: /images/products/jade.jpg
redirect_from:
  - /downloads/jd990
  - /downloads/jd-990
layout: default
permalink: /downloads/jade
performance_test: JadeTestConsole
software_name: Jade
products:
  - id: Jade
  - id: JadeFX
    label: JadeFX (effect version)
---

# Jade – Roland JD-990 synthesizer emulator

Jade is an accurate emulation plugin of the iconic **Roland JD-990 Super JD** synthesizer, the 1993 rack version of the JD-800. Do you want to bring to your live concerts or produce music, using those incredible hi-fi sounds that defined 90s dance music, without bringing a fragile old rack unit around? **Say no more.**

<a href="/images/pages/jade/jade-main.webp"><img class="ui-screenshot" src="/images/pages/jade/jade-main.webp" width="2000" height="706" alt="Jade user interface: the front panel and display of the JD-990, with the four tones on the right"></a>

The plugin **sounds exactly like the real hardware** (unlike other official "emulation plugins"), since it runs the original firmware and DSP code, but with all the modern conveniences of a modern DAW plugin: a full graphical patch editor, easy patch browsing, instant load of SR-JV80 expansion boards and total recall. *No more Insomnia or Voodoo People magic needed to keep your old hardware alive.*

<a href="/images/pages/jade/jade-editor.webp"><img class="ui-screenshot" src="/images/pages/jade/jade-editor.webp" width="2000" height="867" loading="lazy" alt="The Tone page of the Jade editor: the waveform, filter, amplifier, envelopes and LFOs of a tone"></a>

<a id="emulator-downloads-links"></a>

## <span class="inline-icon inline-icon-download" aria-hidden="true"></span>Download Jade
{: #download}

{% include plugin-manager-callout.html text=false tagline=true %}

{% include emulator-downloads.html %}

The [Installation Guide](/docs/installation-guide) explains where the plugin and the ROMs go.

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

<div class="analog-row analog-row-flip">
  <div class="analog-path-text" markdown="1">

  The development of Jade started back in 2025 and required until the end of 2026 to reach a level of understanding and accuracy to be called releasable, mostly due to the sheer amount of complexity and custom-ness of the JD-990.

  The beating heart of the JD-990 is the **Hitachi H8/570** microcontroller. It would be a completely standard and documented part, if it wasn't for its completely undocumented ISP device: a mask-programmable microcode engine that implements mcu perhiperals. Without it fully emulated, the JD-990 wouldn't even boot. To really understand how it worked, we had to decap the microcontroller chip and perform several black-box experiments on a live device.
  
  In the end, we discovered how the ISP performs important functions, like handling of the front panel, DMA for the LCD panel, LFOs, FXM, solo sync, MIDI and more.

  **Jade emulates the full H8/570 microcontroller, running the original firmware accurately instruction-per-instruction, with a high-performance high-level implementation of the ISP core.**

  </div>
  <figure class="chip-die">
    <a href="/images/pages/jade/h8-570-die.webp"><img src="/images/pages/jade/h8-570-die-1000.webp" width="1000" height="1025" loading="lazy" alt="The die of the Hitachi H8/570, annotated: the H8/500 core and its peripherals, the internal RAM, the ISP co-processor, the ISP ROM and the SCM"></a>
    <figcaption>The H8/570 chip under the microscope</figcaption>
  </figure>
</div>

<div class="analog-row">
  <figure class="chip-die">
    <a href="/images/pages/jade/ep-die.webp"><img src="/images/pages/jade/ep-die-1000.webp" width="983" height="1000" loading="lazy" alt="The die of the Fujitsu MB87731A EP chip, annotated: PCM logic, interpolation table, multiplier, and voice state and parameter RAM, with the pads around them"></a>
    <figcaption>The EP chip under the microscope</figcaption>
  </figure>
  <div class="analog-path-text" markdown="1">

  If the H8/570 is the orchestra conductor, the EP is the voice. The **EP** is a custom chip that Fujitsu made for Roland as the MB87731A. It's a PCM sample player chip that features the almost same playback algorithms used in the GP chip (SC-55/JV-80) and XP chip (SC-88/JV-1080). When it comes to sample playback, there is essentially nothing different between the Sound Canvas SC-55, the JV-1080, the JD-990 or JD-800.
  
  It was originally designed for the HP-3700 home piano, and somehow it was recycled for the JD-800 and JD-990. It can play back 32 voices simultaneously, but to reach a 44.1kHz sampling rate it does only 24, so that its per-frame work finishes sooner. It also features a multi-mode filter and amplitude control with smoothing, which for some reason is completely unused in both JD-800 and JD-990.

  **Jade emulates the EP chip with an implementation derived from silicon analysis and hardware probing, using the correct interpolation and DPCM algorithm.**

  </div>
</div>

<div class="analog-row analog-row-flip">
  <div class="analog-path-text" markdown="1">

After the EP sample player, the 24 PCM voices are processed through the **TVF** chip (Fujitsu MB87424A), which uses 14x18 bit of multiplication precision and 28 bit of accumulator precision to implement a multi-mode Chamberlin digital filter and TVA with automatic parameter smoothing. It was originally designed for the S-770, and it found home in the D-70, MV-30, JD-800 and JD-990. It also can do paired voice structures with ring modulation, a feature that has always been possible in the chip, but that only the JD-990 ever made available.

**Jade emulates the TVF chip with an implementation derived from silicon analysis and hardware probing, saturating and distorting like a real JD-990 would** *(unlike the official plugin)*.

  </div>
  <figure class="chip-die">
    <a href="/images/pages/jade/tvf-die.webp"><img src="/images/pages/jade/tvf-die-1000.webp" width="1000" height="970" loading="lazy" alt="The die of the Fujitsu MB87424 TVF chip, annotated: multiplier and its input mux, accumulator, RAM A and RAM B, glide logic, registers, host interface and timing, RAM control, audio I/O, and the sample, CPU and clock pins"></a>
    <figcaption>The TVF chip under the microscope</figcaption>
  </figure>
</div>

<div class="csp-chip">
  <figure class="csp-chip-photo">
    <img src="/images/pages/csp/csp-chip-board.webp" width="600" height="531" loading="lazy" alt="A Toshiba TC6088AF chip with Boss markings, soldered on a circuit board">
    <figcaption>Toshiba TC6088AF, the Roland/Boss CSP</figcaption>
  </figure>
  <div class="csp-chip-text">
    <p>After the EP and TVF, the JD-990 uses two <strong>CSP</strong> chips to sum the 24 voices together, apply Group A and Group B effects. The CSP is a custom DSP chip that Toshiba made for Roland and Boss in 1992 as the TC6088AF. It is one of the most powerful and precise of Roland's custom DSPs of the 90s: an effect program can be up to 1024 steps long, each step can do a 24 × 16 bit multiplication, and the chip has 512 words of 24-bit internal RAM, plus external DRAM for delay lines.</p>
    <b>Jade emulates the two CSP chips perfectly, since it can run the original DSP code exactly as a real chip would.</b>
    <p>On top of that, we can provide all of this with minimal CPU footprint: a JIT recompiler then turns these programs into highly optimised x86 or ARM code that produces exactly the same result as the original unit. Thanks to our optimisation work, you'll be able to run the original algorithms without any compromise, while running at full native speed.</p>
  </div>
</div>

## Usage Guide

Jade is an instrument plugin: load it on an instrument track and play it over MIDI. JadeFX is an effect plugin that runs any audio through the effects of the JD-990: the stereo input plays through the effects of the current patch, and selecting a patch changes the effects.

- **Front panel:** the emulated front panel and display work as on the unit. Click the fields of the display to edit them, drag on them to change their value, and right-click the display to press EXIT.
- **Editor:** the Editor page shows the whole patch at once: the four tones with their waveform, filter, amplifier, LFOs and envelopes, the common settings and the effects. Drag the envelope points to shape them, double-click a tone to solo it, and shift-click the tone tabs to edit several tones together. The Palette page shows one parameter of all four tones side by side, and the Effects panel allows tweaking the Group A and B effects.
- **Patches:** the factory banks, with categories, are browsed and organised in the [Patch Manager](/docs/patch-manager). It also imports JD-990 and JD-800 SysEx and MIDI files, JD-800 and JD-08 banks from Roland's plugins and the Roland Cloud, and the patches of SR-JV80 expansion boards.
- **Stack Mode:** break the limit of the original hardware by emulating up to 8 units in parallel, for up to 192 voices.
- **Expansion boards and data cards:** the menu at the top right fits an SR-JV80 expansion board and a PCM data card, as on the unit (see the ROM notes below). A patch that plays waves of a card remembers which card it needs, as long as it was saved using Jade.
- **Rhythm mode:** rhythm sets are edited on the front panel.
- **Skins:** right-click anywhere in the plugin to export the current skin and make your own, see the [Skinning Guide](/docs/rmlui-skinning).

## Performance test

{% include os-downloads.html product=page.performance_test %}

Find out whether your computer is fast enough before you install. Unpack the performance test, put the ROM files into the same folder and run it. It plays the four demo songs of the JD-990, renders them to `.wav` files and reports how fast your computer renders them compared to real time.

## Asking for help

Please read our Support Guide which can be found [HERE](/docs/support-guide) to find out how and where to get support and assistance for our emulators.

> PRO TIP: To avoid frustration, confusion, and running afoul of the rules, it is essential for all users to read our [FAQ](/docs/faqs) and the Pinned Messages in the various support channels in the Discord; answers to most of the common questions will be found in those locations.

### Notes about ROM/Firmware

Jade needs the firmware of the JD-990, version 1.05, as a 512 KiB `.bin` file, and the three internal wave ROMs, as one 2 MiB `.bin` file each. The wave ROMs are recognised by their content, so their file names do not matter. Where to put the files is in the [Installation Guide](/docs/installation-guide#roms).

SR-JV80 expansion boards and PCM data cards (SO-PCM1, SO-JD80) are optional. Put their `.bin` files into the same folder, with `srjv` or `sr-jv` in the file name of a board and `so-pcm`, `pcm-card` or `so-jd80` in the file name of a card, then choose them in the menu at the top right.

Our emulator(s) work by executing the original code (ROM/firmware) of the device it is emulating; it is not capable of generating audio on its own. Our emulators are intended for use only by legitimate owners of the hardware. As such, owners of these units typically have access to such files through the manufacturer for users entitled to do so, usually in the form of installation packages or OS system updates. We cannot legally provide you with this ROM/firmware as part of the emulator nor provide any assistance nor accept any responsibility or liability for any illegal usage of these emulators. Per our **#rules** published on our Discord server, no discussion of how to acquire ROM/Firmware will be tolerated in our community and may result in a ban.

## Important Notice

Jade is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License, version 3, as published by the Free Software Foundation. It is distributed in the hope that it will be useful, but **without any warranty**, without even the implied warranty of merchantability or fitness for a particular purpose. The GPL entitles you to the complete corresponding [source code](https://github.com/dsp56300/gearmulator). Patch import uses JDTools by Johannes Schultz, under the 3-clause BSD license.

It is the sole responsibility of the user to operate this emulator within the bounds of all applicable laws. Using it with ROM images you are not legally entitled to own is forbidden by copyright law. If you are not legally entitled to use it, please stop using it. This package contains no ROM images.

Roland and the Roland product names in this document are trademarks of Roland Corporation. Jade is an independent project and is not affiliated with, sponsored by or endorsed by Roland.

## Credits

Thanks to [InfoSecDJ](https://infosecdj.net/) for the chip decapping and imaging, [SagaMusix](https://sagamusix.de/) for the initial beta testing and for JDTools, Beely for the UI design (hoping you are doing ok).
