---
title: "88emuPlayer – Roland MT-32, SC-55 and SC-88 emulator"
description: "Play game soundtracks on an emulated Roland MT-32, SC-55 or SC-88. Download 88emuPlayer for Windows, macOS and Linux, hear the modules and connect your game."
image: /images/products/88emuplayer.jpg
redirect_from:
  - /downloads/88emu
  - /downloads/mt32emu
layout: default
permalink: /downloads/88emuplayer
software_name: 88emuPlayer
products:
  - id: 88emuPlayer
    formats: [Standalone]
---

# 88emuPlayer: a MIDI sound module emulator for retro games

Low-level, performant and accurate emulation for the Roland **MT-32**, **CM-32L**, **CM-64**, **SC-55**, **SC-88**, **SC-88pro**, **SC-8850** and more!

Since it's derived from silicon analysis and it run the original firmware, it's the **most accurate emulation around**, while being still performant even on older machines.

<video class="banner-video" width="1048" height="360" autoplay muted loop playsinline poster="/images/pages/88emuplayer/intro.jpg">
  <source src="/images/pages/88emuplayer/intro.mp4" type="video/mp4">
</video>

<table class="supported-devices">
  <caption>Supported devices</caption>
  <tbody>
    <tr><th scope="row">MT-32 family</th><td>MT-32 1.x, MT-32 2.x, MT-100, CM-32L, LAPC-I firmware, CM-32LN, CM-32P, CM-64, PRO-E</td></tr>
    <tr><th scope="row">U family</th><td>MV-30</td></tr>
    <tr><th scope="row">SC-55 family</th><td>SC-55, SC-55mkII, SC-155, SC-155mkII, SCC-1A, SCB-55, SC-55st, CM-300, SCC-1, RLP-3237</td></tr>
    <tr><th scope="row">SC-88 family</th><td>SC-88, SC-88VL, SC-88Pro, SK-88Pro, SC-880, G-800, VE-GS Pro, SC-8820, SC-8850</td></tr>
    <tr><th scope="row">JV/XV family</th><td>JV-1080, XV-3080</td></tr>
  </tbody>
</table>

<a id="emulator-downloads-links"></a>

## <span class="inline-icon inline-icon-download" aria-hidden="true"></span>Download 88emuPlayer
{: #download}
  
{% include plugin-manager-callout.html heading="Install it with the TUS Plugin Manager" text=false tagline=true %}

{% include emulator-downloads.html plugin_notes=false %}

On Linux, `.deb` and `.rpm` packages are on the <a data-release-page href="https://github.com/dsp56300/gearmulator/releases">release page</a>. For DOSBox Staging and other emulators that load CLAP plugins, there is also [88emuClapHeadless](#clap-headless).

Please read the provided [README](https://github.com/dsp56300/gearmulator/blob/main/doc/88emu_readme.md) and these instructions carefully.

**For further information, resources, discussion, and support of our plugins including the absolute latest beta versions (including the most current features and fixes) please visit our [Discord](https://discord.com/invite/WJ9cxySnsM).**

> *This software wouldn't have been possible without the previous efforts of NukeYKT (LA32 and GP chip core, LCD emulator), MAME (reference CPU cores) and many other people that collaborated in the reverse engineering, development and testing effort. Thanks!*

## Demo Videos

<div class="demo-video-grid">
  <iframe width="560" height="315" src="https://www.youtube.com/embed/LFDmDiaVk8o?si=VaIKvNQEK_FElAU9" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
  <iframe width="560" height="315" src="https://www.youtube.com/embed/1iogjyjmRms" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
  <iframe width="560" height="315" src="https://www.youtube.com/embed/grLJ80aV8dY?si=bSqkoSYiAV1lQeFl" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
  <iframe width="560" height="315" src="https://www.youtube.com/embed/9GqdFsza-t0?si=13o8Q_k1KFGJO-gY" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

## Usage Guide

The zip files you can download contains two executable files/apps:
- **88EmuPlayer**: Double click on this one if you want to use the software to play with a MIDI keyboard, playback MIDI files or use it to play retro video games;
- **88EmuCli**: if you want to quickly convert MIDI files into WAV files, without having to wait for the time of the song to pass in real time. This is a console application, so you probably want to run it from your terminal.

> <span class="inline-icon inline-icon-macos" aria-hidden="true"></span> **MacOS users:** macOS quarantines programs downloaded from the internet and can refuse to open 88EmuPlayer or 88EmuCli the first time, saying it could not verify them. Open *System Settings → Privacy & Security*, scroll down to *Security*, click *Open Anyway* next to the message about the program, and confirm. This is needed once per program; for 88EmuCli, run it once in Terminal first so that the message appears. On macOS 14 and earlier, Control-clicking the app in Finder and choosing *Open* also works.

Once you run the application, you can select with device you want to emulate, like the SC-88 or the SC55mkII. Once you click on the device, a dialog will appear helping you correctly installing the necessary ROM files into the emulator.

You can then configure your MIDI inputs and audio outputs in Settings, open/drag MIDI files to be played into the MIDI player area, interact with the hardware buttons to configure the unit.

<img class="ui-screenshot" src="/images/pages/88emuplayer/ui_annotated.jpg" alt="88EmuPlayer User Interface">

**Please refer to the included [README](https://github.com/dsp56300/gearmulator/blob/main/doc/88emu_readme.md) for the rest of the options, features, gotchas, and configuration.**


### Usage for Retro-Gaming

You can use 88EmuPlayer for playing older games that use MT-32/CM-32L, CM-64, General MIDI or GS music.

To achieve this you will need to route the MIDI output of your game or emulator (such as DOSBox, ScummVM or Neko Project) into 88EmuPlayer. If you are in a MacOS or Linux system, an option is available to create a "Virtual MIDI port", so that 88EmuPlayer can already show up as available option in the MIDI configuration of your emulator. If you are in a Windows based system, though, you will need to use a 3rd party software for that, such as [LoopBe1](https://www.nerds.de/en/loopbe1.html) or [loopmidi](https://www.tobias-erichsen.de/software/loopmidi.html).

### 88emuClapHeadless: inside DOSBox Staging and other emulators
{: #clap-headless}

Emulators that can load a CLAP plugin as their MIDI synth, such as DOSBox Staging, can play through 88emu directly, with no virtual MIDI port and no second program running. **88emuClapHeadless** is 88emu as a CLAP instrument without a window: one plugin per device, so you choose the device by picking its plugin in the emulator. It is not meant for a DAW, it has no settings and saves nothing.

{% include os-downloads.html product="88emuPlayer" format="CLAPHeadless" %}

Put the `.clap` file where your emulator looks for CLAP plugins. It finds the ROMs in the folders that the `EMU88_ROM_PATH` environment variable lists (separated by `;` on Windows and `:` on macOS and Linux), and in the folder that DOSBox Staging's `soundcanvas_rom_dir` setting names. A device whose ROMs it cannot find is still listed, but does not start.

### Part Editor

To make the usage easier for musical purposes, we provide a Part Editor for Sound Canvas, MT-32 and CM-32P modules.
The Part Editor can be opened with the Options menu, or by double clicking on the emulated LCD display.

<img class="ui-screenshot" style="margin: 1em auto 1em auto" src="/images/pages/88emuplayer/mixer_editor.png" alt="88EmuPlayer Part Editor Mixer">

For the MT-32, the entire patch and its partials can also be edited.

<img class="ui-screenshot" style="margin: 1em auto 1em auto" src="/images/pages/88emuplayer/mt32_editor.png" alt="88EmuPlayer Part Editor MT-32">

To save the changed part settings, MIDI file export is available. It's also possible to drag a midi region from the dots icon to your DAW.

<img class="ui-screenshot" style="max-width:300px" src="/images/pages/88emuplayer/editor_drag.png" alt="88EmuPlayer Part Editor Drag">


## Asking for help

Please read our Support Guide which can be found [HERE](/docs/support-guide) to find out how and where to get support and assistance for our emulators.  

> PRO TIP: To avoid frustration, confusion, and running afoul of the rules, it is essential for all users to read the provided [README](https://github.com/dsp56300/gearmulator/blob/main/doc/88emu_readme.md) and our FAQ and Pinned Messages in the the various support channels in the Discord; answers to most of the common questions will be found in those locations.

### Notes about ROM/Firmware

Our emulator(s) work by executing the original code (ROM/firmware) of the synth it is emulating; it is not capable of generating audio on its own.  Our emulators are intended for use only by legitimate owners of the hardware synth(s).  As such, owners of these synths typically have access to such files through the manufacturer for users entitled to do so, usually in the form of installation packages or OS system updates.  We cannot legally provide you with this ROM/firmware as part of the emulator nor provide any assistance nor accept any responsibility or liability for any illegal usage of these emulators.  Per our **#rules** published on our Discord server, no discussion of how to acquire ROM/Firmware will be tolerated in our community and may result in a ban.

## Important Notice

88EmuPlayer and 88EmuCli are free software: you can redistribute them and/or modify them under the terms of the GNU General Public License, version 3, as published by the Free Software Foundation. They are distributed in the hope that they will be useful, but **without any warranty**, without even the implied warranty of merchantability or fitness for a particular purpose. `LICENSE.md` contains the full license. The GPL entitles you to the complete corresponding source code. The third-party components listed above keep their own licenses.

It is the sole responsibility of the user to operate this emulator within the bounds of all applicable laws. Using it with ROM images you are not legally entitled to own is forbidden by copyright law. If you are not legally entitled to use it, please stop using it. This package contains no ROM images.

Roland, Sound Canvas, GS and the Roland product names in this document are trademarks of Roland Corporation. Yamaha and XG are trademarks of Yamaha Corporation. 88EmuPlayer is an independent project and is not affiliated with, sponsored by or endorsed by Roland or Yamaha.
