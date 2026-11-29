---
title: "TUS Tools – DSPBridge Server"
description: "Download DSPBridge Server for Windows, macOS and Linux: run the DSP emulation of our plugins on another computer, or in another process, while the plugin in your DAW stays the editor."
layout: default
permalink: /downloads/tus-tools
software_name: DSPBridge Server
products:
  - id: DSPBridgeServer
    label: DSPBridge Server
    tool: true
---

# TUS Tools – DSPBridge Server

**DSPBridge Server** runs the DSP emulation of our plugins in a separate process, on another computer or on another platform. The plugin in your DAW becomes the editor, and the sound is computed on the server. It is a small program for Windows, macOS and Linux that can host as many emulated devices as the computer's CPU and memory allow.

Please read these instructions carefully to save our Discord Server from being overloaded with questions regarding the setup of these tools.

<a id="emulator-downloads-links"></a>

## <span class="inline-icon inline-icon-download" aria-hidden="true"></span>Download DSPBridge Server
{: #download}

{% include plugin-manager-callout.html heading="Install it with the TUS Plugin Manager" text=false tagline=true %}

{% include emulator-downloads.html plugin_notes=false %}

> **Update DSPBridge Server together with the plugins.** The server and the plugins have to speak the same version of the bridge protocol, and it changed in 2.2.28: a server of 2.2.27 or older does not work with the 2.2.28 plugins, and the 2.2.28 server does not work with plugins of 2.2.27 or older.

## Setting it up

How to configure and use DSPBridge is in the [DSP Bridge documentation](/docs/dsp-bridge), and the #emutils-support channel on our [Discord](https://discord.com/invite/WJ9cxySnsM) has further instructions.
