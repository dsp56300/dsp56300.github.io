---
title: "TUS Plugin Manager – install and update all our emulators"
description: "Download the TUS Plugin Manager for Windows, macOS and Linux: one app that installs every The Usual Suspects emulator into your DAW's plugin folders and keeps them up to date."
layout: default
permalink: /downloads/plugin-manager
---

# TUS Plugin Manager – install and update all our emulators

The **TUS Plugin Manager** is the easiest way to get our emulators. It downloads them for you, puts every plugin format into the folder your DAW looks in, and **tells you when an update is out and installs it with one click**.

- Install, upgrade, downgrade or remove any emulator and any plugin format, all from one window.
- See at a glance which version of each emulator you have.
- Back up an emulator's settings, patches, ROMs and skins with one click.
- Finds the plugins you installed by hand before, too.
- Runs on Windows, macOS and Linux.

<img class="ui-screenshot" src="/images/pages/plugin-manager/plugin-manager.webp" width="2000" height="1644" alt="TUS Plugin Manager window listing the emulators, with the installed version of each plugin format and buttons to install, upgrade or remove them">

<a id="emulator-downloads-links"></a>

## <span class="inline-icon inline-icon-download" aria-hidden="true"></span>Download the TUS Plugin Manager
{: #download}

{% include os-downloads.html product="PluginManager" %}

Linux `.deb` and `.rpm` packages are on the <a data-release-page href="https://github.com/dsp56300/gearmulator/releases">release page</a>. Older versions can be found on our [GitHub Releases Page](https://github.com/dsp56300/gearmulator/releases).

## Getting started
{: #getting-started}

<div class="download-started" id="download-started" role="status" hidden>
  <p><strong>Your download has started.</strong> <span id="download-started-detail"></span></p>
</div>

<div class="os-guides" markdown="1">

<details class="os-guide" id="start-macos" data-guide="macos" open markdown="1">
<summary><h3><span class="inline-icon inline-icon-macos" aria-hidden="true"></span>macOS</h3></summary>

The Plugin Manager is not signed with an Apple developer certificate, so the first time you open it macOS cannot verify who made it and refuses to start it. You only have to allow it once:

1. Open the downloaded zip file (Safari usually unpacks it for you) and move **TUS Plugin Manager.app** into your **Applications** folder.
2. Double-click it. macOS says *"TUS Plugin Manager.app" Not Opened*: click **Done**, not *Move to Trash*.
3. Open **System Settings › Privacy & Security** and scroll down to the **Security** section. Next to *"TUS Plugin Manager.app" was blocked to protect your Mac*, click **Open Anyway**.
4. macOS asks once more: click **Open Anyway** again, and confirm with your password or Touch ID if asked.

<div class="mac-steps">
<figure class="mac-step mac-step-dialog"><a class="mac-shot" href="/images/pages/plugin-manager/macos-not-opened.webp"><img src="/images/pages/plugin-manager/macos-not-opened.webp" width="744" height="824" loading="lazy" alt="macOS dialog: “TUS Plugin Manager.app” Not Opened, with the buttons Move to Trash and Done"><span class="mac-highlight mac-highlight-pill" style="left:19.36%;top:71.36%;width:61.29%;height:6.8%"></span></a><figcaption><span class="mac-step-num">2</span>Click <strong>Done</strong></figcaption></figure>
<div class="mac-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M3 12h16m-6-6 6 6-6 6"/></svg></div>
<figure class="mac-step mac-step-settings"><a class="mac-shot" href="/images/pages/plugin-manager/macos-privacy-security.webp"><img src="/images/pages/plugin-manager/macos-privacy-security.webp" width="1704" height="1474" loading="lazy" alt="System Settings, Privacy &amp; Security: under Security, “TUS Plugin Manager.app” was blocked to protect your Mac, with an Open Anyway button"><span class="mac-highlight mac-highlight-settings" style="left:77.35%;top:35.55%;width:12.56%;height:3.26%"></span></a><figcaption><span class="mac-step-num">3</span><strong>Open Anyway</strong> in Privacy &amp; Security</figcaption></figure>
<div class="mac-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M3 12h16m-6-6 6 6-6 6"/></svg></div>
<figure class="mac-step mac-step-dialog"><a class="mac-shot" href="/images/pages/plugin-manager/macos-open-anyway.webp"><img src="/images/pages/plugin-manager/macos-open-anyway.webp" width="744" height="956" loading="lazy" alt="macOS dialog: Open “TUS Plugin Manager.app”?, with the buttons Move to Trash, Open Anyway and Done"><span class="mac-highlight mac-highlight-pill" style="left:19.36%;top:68.2%;width:61.29%;height:5.86%"></span></a><figcaption><span class="mac-step-num">4</span><strong>Open Anyway</strong> again</figcaption></figure>
</div>

From then on it opens like any other app. The plugins it installs need no such step: the Plugin Manager takes care of that itself.

> **On macOS 14 (Sonoma) and earlier** there is a shortcut: Control-click the app in Finder, choose **Open**, and confirm with **Open**.
>
> **If macOS says the app "is damaged"** and only offers to move it to the Trash, it is the same check being stricter. Open **Terminal** and run this, then open the app again:
>
> ```
> xattr -dr com.apple.quarantine "/Applications/TUS Plugin Manager.app"
> ```

</details>

<details class="os-guide" id="start-windows" data-guide="windows" open markdown="1">
<summary><h3><span class="inline-icon inline-icon-windows" aria-hidden="true"></span>Windows</h3></summary>

1. Unpack the zip file, for example into your Documents folder.
2. Run **TUS Plugin Manager.exe**. If Windows shows *Windows protected your PC*, click **More info** and then **Run anyway**.

The plugin folders on Windows belong to the system, so Windows asks for administrator rights when plugins are copied into them. Only that copying runs with those rights, and declining leaves everything as it was.

</details>

<details class="os-guide" id="start-linux" data-guide="linux" open markdown="1">
<summary><h3><span class="inline-icon inline-icon-linux" aria-hidden="true"></span>Linux</h3></summary>

1. Unpack the zip file anywhere in your home folder.
2. Run `usr/local/bin/TUS Plugin Manager` from the unpacked folder.

Prefer your package manager? The `.deb` and `.rpm` packages are on the <a data-release-page href="https://github.com/dsp56300/gearmulator/releases">release page</a>, and our [package repositories](/docs/installation-guide#linux-install-and-update-with-our-package-repositories) keep the emulators themselves updated along with the rest of your system.

</details>

</div>

## Using it

1. Tick the emulators and plugin formats you want and click **Install selected**. Nothing is ticked on the first start, and the Plugin Manager remembers what you tick.
2. Put the ROM of each emulator into its `roms` folder. We cannot provide ROMs; the [Installation Guide](/docs/installation-guide#roms) explains where they go.
3. Let your DAW rescan its plugins, or simply restart it.

Emulators with an update are listed first, under **Updates available**, and **Upgrade all** installs every one of them. Click an emulator to see its changelog, uninstall it or back it up. Donators can use **Donator login** to add the builds for the emulators they support.

Every option, and which folder each plugin format goes into, is described in the [Installation Guide](/docs/installation-guide#the-plugin-manager).

### Installing on a computer without a network
{: #offline-install}

The **Offline** page prepares a folder with the newest builds of the emulators and formats you tick, for this computer or for another system, together with the Plugin Manager for that system. Copy the folder to the computer without a network, start the Plugin Manager in it, and it installs from there. A folder of archives you downloaded from our release pages works as well: choose it as the folder to install from. In **Preferences** you can also keep every download in a folder, which then works as an offline install too.

## Asking for help

The Plugin Manager writes a `log.txt` into **Documents/The Usual Suspects/PluginManager/config** (on Linux **~/.local/share/The Usual Suspects/PluginManager/config**). Please attach it and `installed.json` from the same folder when you ask for help: together they show what the Plugin Manager did, which a description of the problem cannot.

How and where to get support is in our [Support Guide](/docs/support-guide), and our [Discord](https://discord.com/invite/WJ9cxySnsM) has the latest news and beta versions.

{% include plugin-manager-release.html %}

<script>
(function () {
  var pm = window.tusPluginManager;
  var buttons = document.querySelectorAll('.os-download-buttons[data-product="PluginManager"] [data-os]');
  var notice = document.getElementById('download-started');
  var detail = document.getElementById('download-started-detail');
  var guides = document.querySelector('.os-guides');
  var panels = guides.querySelectorAll('.os-guide');

  // The panels are open in the HTML so that nothing is hidden without JavaScript;
  // from here on only the one that matters is open.
  function openOnly(guide) {
    Array.prototype.forEach.call(panels, function (p) { p.open = p === guide; });
  }

  // A link straight to a panel, such as #start-linux, opens that one
  function linkedGuide() {
    var guide = /^#start-/.test(location.hash) && document.getElementById(location.hash.slice(1));
    return guide && guide.classList.contains('os-guide') ? guide : null;
  }

  // Open the steps for this system and put them first, right under the buttons
  function showGuide(file, scroll) {
    var platform = pm.platforms[file];
    if (!platform) return null;
    var guide = document.getElementById('start-' + platform.guide);
    guides.insertBefore(guide, guides.firstElementChild);
    openOnly(guide);
    if (scroll) document.getElementById('getting-started').scrollIntoView({ behavior: 'smooth' });
    return platform;
  }

  var linked = linkedGuide();
  openOnly(linked);
  window.addEventListener('hashchange', function () {
    var guide = linkedGuide();
    if (guide) openOnly(guide);
  });

  function announce(file, url) {
    var platform = showGuide(file, true);
    if (!platform) return;
    detail.innerHTML = '';
    detail.appendChild(document.createTextNode('Here is how to start the Plugin Manager on ' + platform.label + '. If the download did not start, '));
    var retry = document.createElement('a');
    retry.href = url;
    retry.textContent = 'click here';
    detail.appendChild(retry);
    detail.appendChild(document.createTextNode('.'));
    notice.hidden = false;
  }

  // Tag the visitor's system, and open it unless a link asked for another one
  pm.detect().then(function (file) {
    if (!file) return;
    var guide = document.getElementById('start-' + pm.platforms[file].guide);
    guide.classList.add('os-guide-yours');
    if (!linked) showGuide(file, false);
  });

  // The download goes ahead in the background; meanwhile, show what to do with it.
  // os-downloads.html points the buttons at the files.
  Array.prototype.forEach.call(buttons, function (button) {
    button.addEventListener('click', function () { announce(button.getAttribute('data-os'), button.href); });
  });

  pm.latest().then(function (version) {
    Array.prototype.forEach.call(document.querySelectorAll('[data-release-page]'), function (link) {
      link.href = 'https://github.com/dsp56300/gearmulator/releases/tag/' + version;
    });

    // Arriving from the home page's download button: start the download here, where the steps are
    var requested = new URLSearchParams(location.search).get('download');
    if (requested && pm.platforms[requested]) {
      history.replaceState(null, '', location.pathname + location.hash);
      var url = pm.url(version, requested);
      announce(requested, url);
      location.href = url;
    }
  }).catch(function () { /* keep the links to the releases page */ });
})();
</script>
