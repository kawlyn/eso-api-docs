+++
title = "GetRadarCountUIPosition"
api_version = "101051"
category = "General"
+++

# GetRadarCountUIPosition

Returns the screen position offsets for the radar count UI element.

## Signature

```lua
GetRadarCountUIPosition()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| x | number | The horizontal offset for the radar count UI element. |
| y | number | The vertical offset for the radar count UI element. |

## Example

```lua
local radarCountOffsetX, radarCountOffsetY = GetRadarCountUIPosition()
radarCountControl:SetAnchor(CENTER, GuiRoot, TOPLEFT, radarCountOffsetX, radarCountOffsetY)
