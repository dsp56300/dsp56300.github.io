---
title: "FLV99 – free Yamaha SY99 synth plugin (VST, AU, CLAP)"
description: "The most accurate free Yamaha SY99 emulation: the original firmware, AFM synthesis, AWM2 samples and effects, with a full voice editor, a wave editor and sample import. Currently in alpha."
image: /images/products/flv99.jpg
redirect_from:
  - /downloads/sy99
  - /downloads/sy-99
layout: default
permalink: /downloads/flv99
software_name: FLV99
products:
  - id: FLV99
# Hidden until FLV99FX is released: add it here, and remove the comment tags in the Usage Guide
#  - id: FLV99FX
#    label: FLV99FX (effect version)
---

# FLV99 – Yamaha SY99 synthesizer emulator

FLV99 is an accurate emulation plugin of the **Yamaha SY99**, the 1991 flagship that took FM synthesis further than any DX: six-operator AFM with 45 algorithms, sampled AWM2 waves that can modulate the FM operators, resonant filters and two effect processors.

<a href="/images/pages/flv99/flv99-operators.webp"><img class="ui-screenshot" src="/images/pages/flv99/flv99-operators.webp" width="2000" height="1272" alt="The operator page of FLV99: the six operators of an AFM element, the FM matrix and the envelope of an operator"></a>

The plugin runs the synth's original firmware on emulated chips, and puts everything that was hidden behind the menus of its small display on a full editor, with a wave editor for your own samples.

<a href="/images/pages/flv99/flv99-effects.webp"><img class="ui-screenshot" src="/images/pages/flv99/flv99-effects.webp" width="2000" height="1272" loading="lazy" alt="The effects page of FLV99: the routing of the two effects, the effect sends and the parameters of a reverb"></a>

<a id="emulator-downloads-links"></a>

## <span class="inline-icon inline-icon-download" aria-hidden="true"></span>Get the FLV99 alpha
{: #download}

FLV99 is currently in closed alpha and has no public download yet. Join our [Discord]({{ site.data.products.alpha_url }}) to follow its development and to find out about access to the alpha.

{% comment %} Hidden until FLV99 is released publicly: replace the heading ("Download FLV99") and the paragraph above with this, set its status in _data/products.yml to released and add it to the navigation in _config.yml

{% include plugin-manager-callout.html text=false tagline=true %}

{% include emulator-downloads.html %}

{% endcomment %}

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

The sound section of the SY99 is a chain of Yamaha custom chips, most of them present twice: one path for the 16 FM voices, one for the 16 sample voices. FLV99 emulates each of them, and the **Hitachi H8/532** microcontroller that runs the original firmware.

| Chip | What it does |
|---|---|
| EGM (YM7103) and OPS3 (YM7107) | The FM engine: the envelopes and pitch, and the six operators of each AFM voice |
| M3 (YM7119) | The sample player for the AWM2 waves, and the filters and amplifiers of both sample and FM voices |
| PAN (YM7102) | The panning of each voice, with its own envelope, and the link to the effects |
| DSP2 (YM6007) | The two effect units, running the original effect programs |

The output of the sample player is also wired into the FM operators. This is how a sample can modulate an FM voice on the SY99, and it works the same way in the emulation.

To get the chips right, we connected a test rig to the main board of a real SY99, played the same notes on the board and on the emulation, and compared the digital signals between the chips sample by sample.

**FLV99 emulates these chips with integer models derived from those measurements, not with a generic FM engine.**

## Usage Guide

FLV99 is an instrument plugin: load it on an instrument track and play it over MIDI.

{% comment %} Hidden until FLV99FX is released
FLV99FX is the effect version: it plays its audio input through the effects of the current voice.
{% endcomment %}

- **Voice editor:** a voice has up to four elements, AFM or AWM, mixed with the Element Mix faders. The Voice pages edit what the elements share, the controllers and the effects; the Element pages edit the source, filters, pitch and LFO of the selected element.
- **Operators and FM matrix:** the operators of an AFM element are edited in a table, their routing in the FM matrix, with the direct, feedback and delay connections drawn between them. The envelopes are drawn as graphs whose points can be dragged.
- **Drum sets:** choose Drum Set in the structure menu. The drum keys page has a clickable keyboard to pick a key, which plays its note.
- **Wave editor:** edits the samples of the AWM waveforms while the synth plays. Import Sample and Import Multi load a sample or a whole multi-sample into the free waveforms, from WAV files, SY99 and TX16W files, and the disks and programs of other samplers.
- **Patches:** voices are browsed and organised in the Browser, the [Patch Manager](/docs/patch-manager). It imports SY99 and SY77 disk files and voice cards, TX16W setups and SysEx dumps, also from floppy images and zip archives. Samples are saved with the project and the patch, packed losslessly.
- **ROMs:** if more than one ROM set is found, the ROM name in the footer becomes a list to switch between them. The selection is saved with the project. ROM sets and wave cards can be in subfolders of the ROM folder.
- **Skins:** right-click anywhere in the plugin to export the current skin and make your own, see the [Skinning Guide](/docs/rmlui-skinning).

## Asking for help

Please read our Support Guide which can be found [HERE](/docs/support-guide) to find out how and where to get support and assistance for our emulators.

> PRO TIP: To avoid frustration, confusion, and running afoul of the rules, it is essential for all users to read our [FAQ](/docs/faqs) and the Pinned Messages in the various support channels in the Discord; answers to most of the common questions will be found in those locations.

### Notes about ROM/Firmware

FLV99 needs the ROMs of a Yamaha SY99: the internal mask ROM of its CPU, the program ROM IC111 and the data ROMs IC112 and IC113. The sequencer ROM is optional. The wave ROM is optional too, but without it the preset AWM waves are silent, and only FM voices and your own samples play. The plugin recognises the files by their content, so they can have any name. The operating systems 1.13, 1.57 and 1.60 (Wohmart, with 8 MB of sample RAM) are supported. Where to put the files is in the [Installation Guide](/docs/installation-guide#roms).

Our emulator(s) work by executing the original code (ROM/firmware) of the device it is emulating; it is not capable of generating audio on its own. Our emulators are intended for use only by legitimate owners of the hardware. As such, owners of these units typically have access to such files through the manufacturer for users entitled to do so, usually in the form of installation packages or OS system updates. We cannot legally provide you with this ROM/firmware as part of the emulator nor provide any assistance nor accept any responsibility or liability for any illegal usage of these emulators. Per our **#rules** published on our Discord server, no discussion of how to acquire ROM/Firmware will be tolerated in our community and may result in a ban.

## Important Notice

FLV99 is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License, version 3, as published by the Free Software Foundation. It is distributed in the hope that it will be useful, but **without any warranty**, without even the implied warranty of merchantability or fitness for a particular purpose. The GPL entitles you to the complete corresponding [source code](https://github.com/dsp56300/gearmulator).

It is the sole responsibility of the user to operate this emulator within the bounds of all applicable laws. Using it with ROM images you are not legally entitled to own is forbidden by copyright law. If you are not legally entitled to use it, please stop using it. This package contains no ROM images.

Yamaha and the Yamaha product names in this document are trademarks of Yamaha Corporation. FLV99 is an independent project and is not affiliated with, sponsored by or endorsed by Yamaha.
