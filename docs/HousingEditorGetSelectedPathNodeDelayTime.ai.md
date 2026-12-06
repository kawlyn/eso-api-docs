+++
title = "HousingEditorGetSelectedPathNodeDelayTime"
api_version = "101051"
category = "General"
+++

# HousingEditorGetSelectedPathNodeDelayTime

Returns the delay time in milliseconds for the selected path node in the housing editor.

## Signature

```lua
HousingEditorGetSelectedPathNodeDelayTime()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeMS | integer | The delay time in milliseconds for the selected path node. |

## Example

```lua
local delayTimeMS = HousingEditorGetSelectedPathNodeDelayTime()
local delayTimeS = ZO_FormatTimeMilliseconds(delayTimeMS, TIME_FORMAT_STYLE_SHOW_LARGEST_UNIT, TIME_FORMAT_PRECISION_SECONDS)
zo_strformat(SI_HOUSING_EDITOR_PATH_NODE_WAIT_TIME, ZO_SELECTED_TEXT:Colorize(delayTimeS))
