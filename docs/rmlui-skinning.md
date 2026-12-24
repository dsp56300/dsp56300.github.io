---
title: "Skinning Guide"
layout: default
permalink: /docs/rmlui-skinning
---

# RmlUI – New GUI Rendering Engine & Skinning System

Version 2.0 of our plugins come with a completely new GUI rendering and skinning system: [RmlUI](https://mikke89.github.io/RmlUiDoc/)

RmlUI is a UI engine that is loosely based on html / CSS2, but written entirely in C++ and supports hardware accelerated rendering.

Skin developers are encouraged to read the [RmlUI Documentation](https://mikke89.github.io/RmlUiDoc/) to know how skins have to be developed.

Previous versions used the Juce UI framework. We extended this by introducing a json based UI definition to provide basic skinning abilities. However, this system had several drawbacks that we wanted to get rid of:

- Slow software rendering (Juce 7, Windows)

- Text rendering issues (Juce 8)

- Rendering differences between platforms

- No built-in method for data driven layout or skinning

RmlUI, based on CSS2 and html, offers a much greater flexibility:

- It will improve our iteration times when developing the UI for future plugins due to automatic layouting capabilities, such as tables, flex boxes and weights

- The cascading style sheets allows skin designers to apply their vision of a great UI to our plugins at a much larger extent. Hardware accelerated rendering on all platforms and an integrated animation system are the fundamentals for a modern and flexible UI.

For this to work, we had to rewrite everything related to the GUI of our existing plugins. Osirus & OsTIrus are the first plugins that are released with the new UI system, the other plugins will follow soon.

> **Related guides:** For scripting your skins with Lua, see the [Lua Scripting Guide](/docs/lua-scripting). To draw custom, data-driven graphics on a `<canvas>` element from Lua, see the [Canvas Scripting Guide](/docs/canvas-scripting).

1. [Existing Skins](#existing-skins)
2. [Custom Controls](#custom-controls)
    1. [button](#button)
    2. [combo](#combo)
    3. [knob](#knob)
3. [Vector Images](#vector-images)
4. [Window Size](#window-size)
5. [Data Binding](#data-binding)
    1. [plugin](#plugin)
    2. [partCurrent and part0 to part15](#partcurrent-and-part0-to-part15)
6. [Parameter Binding](#parameter-binding)
7. [Built-in data for RmlUI](#built-in-data-for-rmlui)
8. [Includes](#includes)
9. [Debugging](#debugging)
10. [Use it wisely](#use-it-wisely)

## Existing Skins

There are a lot of skins out there for our plugins and we do want to keep them. That's why we've created a skin converter that converts old json based skins to RmlUI when loading them for the first time.

Note that automated skin conversion might imply subtle differences to the previous look, especially for text rendering. It is meant to be a tool for skin developers to help conversion of the json based skin files to rml/rcss based skins. It is recommended that authors of skins use the automated conversion as a starting point before manual polishing and do a re-release.

If you use a json based skin, ask the skin developer for an update. All skins that are integrated in our plugins have been converted already.

## Custom Controls

We have extended RmlUI slightly with some custom controls that didn't exist before.

| **Element Tag** | **Description** |
| --- | --- |
| **button** | A button that can be bound to a plugin parameter. |
| **combo** | A dropdown menu to adjust a plugin parameter |
| **knob** | A rotary knob to adjust a parameter |
| **splitter** | A vertical element that can be used to adjust the size of two neighbouring elements |

### button

The button is an element that can modify a parameter or change its current value. The following attributes exist:

| **Attribute** | **Description** |
| --- | --- |
| isToggle | If set to one, the button is a toggle button, i.e. it will toggle the "checked" state every time it is clicked |
| valueOn | The value to send if the button is checked. If not specified, default is 1 |
| valueOff | The value to send if the button is unchecked. If not specified, the default is 0 |

Note that if you specify a value for **valueOn** you also may want to specify a value for **valueOff**, otherwise, a parameter is not modified if the button becomes unchecked.

By leaving **valueOff** unspecified you can have multiple toggle buttons side by side to create a selector, for example, to select a filter type of a synthesizer. An example how this can be done in the latest version of OsTIrus:

![](/images/posts/rmlui-new-gui-rendering-engine-skinning-system/grafik.png)

```
<div .... data-model="partCurrent">
	<button id="Filter1Mode_LP" isToggle="1" param="Filter1 Mode" valueOn="0"/>
	<button id="Filter1Mode_HP" isToggle="1" param="Filter1 Mode" valueOn="1"/>
	<button id="Filter1Mode_BP" isToggle="1" param="Filter1 Mode" valueOn="2"/>
	<button id="Filter1Mode_BS" isToggle="1" param="Filter1 Mode" valueOn="3"/>
</div>
```

### combo

The combo element opens a dropdown menu as soon as it is clicked and displays the current value of a parameter as text. Example:  

```
<combo data-model="partCurrent" param="Lfo3 Destination"/>
	<combotext/>
</combo>
```

The combo element uses a child to display the text value to allow free placement of the text inside its parent.  
  
The following property / attribute can be set (either via RCSS property or attribute directly on the element):

```
items-per-column
```

Set this to any number greater than zero to specify the number of rows that are displayed per column before a new column is created. This allows to display values in a grid. It may be useful for parameters with a lot of values to select from. An example from OsTIrus is the wave select parameter, it uses a value of 16:

![](/images/posts/rmlui-new-gui-rendering-engine-skinning-system/grafik-5.png)

### knob

The knob is similar to a horizontal or vertical slider but uses a [spritesheet](https://mikke89.github.io/RmlUiDoc/pages/rcss/sprite_sheets.html) to display the current value, it can be used for rotary knobs.

It requires to have a style attached and that style needs to have the following two properties set:

| **Property** | **Description** |
| --- | --- |
| frames | The number of images that should be used. Example: 128 |
| spriteprefix | The prefix that should be used to address a sprite of a spritesheet. The prefix is used and concatenated with a 3 digit number to define the sprite name that is used to display the current value |

Example:

RCSS

```
...
@spritesheet knob_small
{
	knob_small_000: 0px 0px 70px 70px;
	knob_small_001: 70px 0px 70px 70px;
	knob_small_002: 140px 0px 70px 70px;
	.....
	knob_small_127: 770px 280px 70px 70px;
	src: knob_small.png;
}
.mySmallKnob
{
	frames: 128;
	spriteprefix: knob_small_;
}
...
```

RML

```
...
<knob class="mySmallKnob" data-model="partCurrent" param="Lfo1 Rate"/>
<knob class="mySmallKnob" data-model="partCurrent" param="Lfo2 Rate"/>
<knob class="mySmallKnob" data-model="partCurrent" param="Lfo3 Rate"/>
...
```

## Vector Images

Besides the usual bitmaps, skins can use SVG images through the `svg` element:

```
<svg src="logo.svg" class="jucePos" style="left: 20dp; top: 20dp; width: 200dp; height: 60dp;"/>
```

Drop the `.svg` file into your skin folder next to the PNGs, it is bundled with the skin like
any other asset.

The image is rasterized at the size the element is actually drawn at, and rasterized again
whenever that size changes. A vector logo or icon therefore stays sharp at every GUI scale,
where a PNG has to be authored at the largest size you expect and is resampled everywhere
else. That makes SVG a good fit for logos, icons and panel lettering, while spritesheet-based
controls like knobs remain bitmaps.

`width` and `height` attributes on the element (not the style) set the intrinsic size that
layout uses when you do not size the element yourself:

```
<svg src="logo.svg" width="200" height="60"/>
```

The `image-color` and `opacity` properties apply to an `svg` element the same way they apply
to an `img`, so a single monochrome file can be tinted per skin or per state:

```
svg:hover
{
	image-color: #ffcc00;
}
```

Note that only the element exists, there is no `svg()` decorator - to use a vector image as a
background, place the `svg` element behind your content rather than decorating a container
with it.

## Window Size

The size of the plugin window comes from the skin. The `<body>` element needs an explicit size, and its
`rootScale` attribute sets how large that size is shown at a GUI scale of 100%:

```
<body id="Root" rootScale="0.5" style="left: 0dp; top: 0dp; width: 2518dp; height: 1024dp;">
```

This skin opens at 1259 x 512 pixels. The window keeps the aspect ratio of the body: resizing it, or picking a
GUI scale from the context menu, scales the whole skin up or down.

### Changing the Size at Runtime

A skin may change the size of its body while it is running, for example to fold away an editing panel and
leave only the front panel on screen. The window follows: it takes on the new size and aspect ratio at the
same GUI scale, so nothing gets larger or smaller, there is just more or less of the skin.

Only an explicit size counts. A body sized with `auto` or a percentage is ignored, because that size follows
the window instead of defining it.

The easiest way is a class that overrides the height. Put the size into your RCSS rather than into the
body's `style` attribute, as an inline style wins over any class:

```
body
{
	left: 0dp;
	top: 0dp;
	width: 2518dp;
	height: 1024dp;
}

body.folded
{
	height: 280dp;
}
```

Toggle the class from [Lua](/docs/lua-scripting). Storing the state in a
[skin variable](/docs/lua-scripting#skin-variables) makes every plugin instance remember whether it was folded,
as part of the host project:

```
<head>
	...
	<script>
function setFolded(folded)
  document:SetClass("folded", folded)
  skinvars.set("folded", folded)
end

function toggleFold()
  setFolded(not document:IsClassSet("folded"))
end

function initFold()
  document:SetClass("folded", skinvars.get("folded") == 1)
  -- a project that is loaded while the editor is open reports its variables as changes
  skinvars.onChange("folded", function(value)
    document:SetClass("folded", value == 1)
  end)
end
	</script>
</head>
<body id="Root" rootScale="0.5" onload="initFold()">
	<div id="foldButton" onclick="toggleFold()"/>
	...
</body>
```

Use `"global"` as the scope of the skin variable instead if every instance should share one setting.

### Free Window Mode

Everything above is the fixed window mode: the window has the size of the skin, and making it larger makes the
skin larger. A skin can choose the free window mode instead, where a larger window gives the skin more room:

```
<body id="Root" rootScale="0.5" windowMode="free" windowWidth="2000" windowHeight="1200">
```

- The body follows the window, so give it `width: 100%` and `height: 100%` and lay out its content with flex boxes
  or percentages rather than at fixed positions.
- `windowWidth` and `windowHeight` are required and set, in dp, the size of the window the first time it opens.
- The window can be resized to any size, there is no fixed aspect ratio. Each plugin instance remembers its window
  size as part of the host project.
- The GUI scale becomes a zoom: the window keeps its size, and the skin gets larger or smaller inside it, which
  leaves it less or more room. The zoom is shared by all instances, like the GUI scale.
- `min-width`, `min-height`, `max-width` and `max-height` of the body limit the window size. They are in dp, so the
  limits follow the zoom, and changing them at runtime resizes the window, for example a class with a `max-height`
  folds it.
- The document receives a `resize` event whenever the room changes, from the window or from the zoom. It arrives
  before the new layout is done.

A part of the skin that keeps its design size, a front panel for example, goes into a container that scrolls:

```
body
{
	width: 100%;
	height: 100%;
	min-width: 1000dp;
	min-height: 600dp;
	display: flex;
	flex-direction: column;
}

#toolbar
{
	flex: 0 0 80dp;
}

#scroller
{
	flex: 1 1 auto;
	overflow: auto;
}

#frontPanel
{
	display: block;
	position: relative;
	width: 3400dp;
	height: 2000dp;
}
```

Note the `display: block`: RmlUi has no default style sheet, a `div` is an inline element unless your RCSS says
otherwise, and an inline element ignores `width` and `height`.

## Data Binding

RmlUI supports data buindings in various forms. To get an overviev you're encouraged to read the [RmlUI documentation](https://mikke89.github.io/RmlUiDoc/pages/data_bindings.html).

We defined the following data models:

- plugin

- partCurrent

- part0 - part15 (the actual number of parts depend on the emulated device)

### plugin

The **plugin** data model has the following attributes that can be used to display the plugin name or version information and provides some other useful things:

| **Attribute** | **Description** | **Examples** |
| --- | --- | --- |
| name | The plugins name | Osirus |
| vendor | The plugins vendor name | The Usual Suspects |
| versionString | Version number as human-readable string | 2.0.0 |
| versionNumber | Version number as integer | 200000 |
| versionDate | The build date | Aug 13 2025 |
| versionTime | The build time in 24 format | 23:45 |
| versionDateTime | The build date and time combined | Aug 13 2025 23:45 |
| deviceModel | The specific device model that is being emulated. This is currently only used for Osirus & OsTIrus but might get used for future plugins as well.      By using this you can disable certain controls that are not available on all models. | A, B, C, TI, TI2, Snow |
| multiMode | For devices that support this, indicates if multi/performance mode is enabled, i.e. multiple parts are active.      The value is 1 if enabled, 0 otherwise | 0, 1 |
| currentPart | Indicates which part is currently selected.   If multi mode is not enabled, this value is 0 | 0 - 15 |
| today | The date of today in format YYYY-MM-DD | 2025-10-31 |

### partCurrent and part0 to part15

The data models **partCurrent** and **part0** - **part15** contain information about every exposed plugin parameter.

While **part0** to **part15** contain the parameter values for each individual part, **partCurrent** contains the parameter values for the part that is currently selected.  
Note that all parameters that do not have a part, for example parameters for a Multi, are available as **part0**.

The parameter definition for each plugin is a json file that is included in the plugin, the parameter property that is used for RmlUI from the json is **name**:

| Plugin | Link |
| --- | --- |
| Osirus | [https://github.com/dsp56300/gearmulator/blob/main/source/axel/osirusJucePlugin/parameterDescriptions_C.json](https://github.com/dsp56300/gearmulator/blob/main/source/axel/osirusJucePlugin/parameterDescriptions_C.json) |
| OsTIrus | [https://github.com/dsp56300/gearmulator/blob/main/source/axel/osTIrusJucePlugin/parameterDescriptions_TI.json](https://github.com/dsp56300/gearmulator/blob/main/source/axel/osTIrusJucePlugin/parameterDescriptions_TI.json) |
| Vavra | [https://github.com/dsp56300/gearmulator/blob/main/source/waldi/microq/mqJucePlugin/parameterDescriptions_mq.json](https://github.com/dsp56300/gearmulator/blob/main/source/waldi/microq/mqJucePlugin/parameterDescriptions_mq.json) |
| Xenia | [https://github.com/dsp56300/gearmulator/blob/main/source/waldi/xt/xtJucePlugin/parameterDescriptions_xt.json](https://github.com/dsp56300/gearmulator/blob/main/source/waldi/xt/xtJucePlugin/parameterDescriptions_xt.json) |
| Nodal Red 2X | [https://github.com/dsp56300/gearmulator/blob/main/source/claudia/n2x/n2xJucePlugin/parameterDescriptions_n2x.json](https://github.com/dsp56300/gearmulator/blob/main/source/claudia/n2x/n2xJucePlugin/parameterDescriptions_n2x.json) |
| JE-8086 | [https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeJucePlugin/parameterDescriptions_je.json](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeJucePlugin/parameterDescriptions_je.json) |
| Goldfinger | [https://github.com/dsp56300/gearmulator/blob/main/source/waldi/q/goldfingerJucePlugin/parameterDescriptions_q.json](https://github.com/dsp56300/gearmulator/blob/main/source/waldi/q/goldfingerJucePlugin/parameterDescriptions_q.json) |
| BlueGiant | [https://github.com/dsp56300/gearmulator/blob/main/source/nova/novaJucePlugin/parameterDescriptions_nova.json](https://github.com/dsp56300/gearmulator/blob/main/source/nova/novaJucePlugin/parameterDescriptions_nova.json) |
| Jade | [https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/jade/jadeJucePlugin/parameterDescriptions_jade.json](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/jade/jadeJucePlugin/parameterDescriptions_jade.json) |
| SoniqVX | [https://github.com/dsp56300/gearmulator/blob/main/source/enzo/soniqvx/soniqVxJucePlugin/parameterDescriptions_soniqvx.json](https://github.com/dsp56300/gearmulator/blob/main/source/enzo/soniqvx/soniqVxJucePlugin/parameterDescriptions_soniqvx.json) |
| Triplex-R-330 | [https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/sxx330/srv330JucePlugin/parameterDescriptions_srv330.json](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/sxx330/srv330JucePlugin/parameterDescriptions_srv330.json) |
| Triplex-D-330 | [https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/sxx330/sde330JucePlugin/parameterDescriptions_sde330.json](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/sxx330/sde330JucePlugin/parameterDescriptions_sde330.json) |
| Triplex-X-330 | [https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/sxx330/sdx330JucePlugin/parameterDescriptions_sdx330.json](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/sxx330/sdx330JucePlugin/parameterDescriptions_sdx330.json) |
| OL-3S | [https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/ol3s/ol3sJucePlugin/parameterDescriptions_ol3s.json](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/ol3s/ol3sJucePlugin/parameterDescriptions_ol3s.json) |
| DigiSpace | [https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/digispace/digiSpaceJucePlugin/parameterDescriptions_digispace.json](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/digispace/digiSpaceJucePlugin/parameterDescriptions_digispace.json) |
| CandyVerb | [https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/candyverb/candyVerbJucePlugin/parameterDescriptions_candyverb.json](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/candyverb/candyVerbJucePlugin/parameterDescriptions_candyverb.json) |

As an example, we use the parameter **Filter1 Mode** from Osirus. Due to the nature of rml, the parameter name is modified to result in a valid variable name. Therefore, all spaces are replaced by underscores.

The following variables for this parameter are available:

| **Variable Name** | **Example Value** |
| --- | --- |
| Filter1_Mode_value | 2 |
| Filter1_Mode_min | 0 |
| Filter1_Mode_default | 0 |
| Filter1_Mode_max | 7 |
| Filter1_Mode_text | BandPass |

If you wanted to display the current value of the filter mode as text, you would do:

```
<div data-model="partCurrent">{{Filter1_Mode_text}}</div>
```

## Parameter Binding

To bind a parameter to an element, a new attribute **param** has been introduced. **Using this instead of binding to parameter variables directly is a strong requirement to make things such as hovering / tooltips work.** It is not required to just display the current value of a parameter, as in the previous example in section _Data Binding_, but it has to be used for any element that the user can interact with.

Lets say that you want to bind a knob to the parameter **Filter1 Mode**, you can do that like this:

```
<knob data-model="partCurrent" param="Filter1 Mode"/>
```

By using this attribute you not only bind the current value but the parameter minimum, maximum and default values are bound too. Also, you can specify the parameter name as-is, as the attribute value is a string that is not restricted to the variable name scheme.

## Built-in data for RmlUI

We have a couple of files that are integrated into our plugins to define a default style. All of these files can be overwritten by adding files with the same name to a skin folder.

**However, this is strongly discouraged! If we update the files, your skins might break!** The better approach is to define individual styles to overwrite the existing ones. Note that the last defined style has priority so all you need to do is to include the integrated styles first, then include your own styles to overwrite existing ones.

The plugins rely on certain data to exist, for example, the patch manager RmlUI elements need to be present somewhere or the plugin will report an error while loading your skin. Therefore, replacing default files with custom ones should be handled with care.

| **File** | **Description** |
| --- | --- |
| tus_default.rcss | Defines all global default styles for fonts, menus and more |
| tus_juceskin.rcss | Additional styles that are used for skins that are converted from json to rml. |
| tus_patchmanager.rcss / tus_patchmanager.rml | These two files are used to define the default style and the layout of the patch manager. The recommended approach is to not touch these but only generate overwriting styles in a skin. |
| tus_colorpicker.rcss /   tus_colorpicker.rml | The color picker is used by the patch manager. |

You can find these files at [https://github.com/dsp56300/gearmulator/tree/main/source/jucePluginData](https://github.com/dsp56300/gearmulator/tree/main/source/jucePluginData)

## Includes

You can (and should) use includes to structure your work. The integrated skins make use of both rcss includes and templates. An example from the integrated OsTIrus skin:

```
<link type="text/template" href="tus_colorpicker.rml"/>
<link type="text/template" href="tus_patchmanager.rml"/>
<link type="text/rcss" href="tus_default.rcss"/>
<link type="text/rcss" href="tus_juceskin.rcss"/>
<link type="text/rcss" href="VirusTI_Trancy.rcss"/>
```

However, please note that paths are not supported, neither relative nor absolute. The only valid _href_ is a filename.

## Debugging

RmllUI comes with an integrated debugger. This debugger allows you to render outlines of elements, furthermore you can select any element to inspect its properties.

![](/images/posts/rmlui-new-gui-rendering-engine-skinning-system/grafik-6.png)

The debugger is disabled by default. You can enable the debugger in the Developer Options.

![](/images/posts/rmlui-new-gui-rendering-engine-skinning-system/grafik-4.png)

For faster skin development, once the Reload option is enabled, the skin is reloaded from disk immediately every time you hit the F5 key.

## Use it wisely

The new skinning system is very powerful. If you want, you can change the style of everything, including all menus, icons, everything can be changed by overwriting existing default styles with custom ones that are part of a skin.

However, having the ability to do so does not mean that you **should** do so. Keep in mind that people are used to a consistent experience across our plugins, especially for global things like our patch manager or menus.
