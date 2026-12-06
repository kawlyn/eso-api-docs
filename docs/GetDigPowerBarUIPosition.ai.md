+++
title = "GetDigPowerBarUIPosition"
api_version = "101051"
category = "General"
+++

# GetDigPowerBarUIPosition

Returns the offset coordinates for the digging power bar UI element.

## Signature

```lua
GetDigPowerBarUIPosition()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| x | number | The horizontal offset for the digging power bar UI. |
| y | number | The vertical offset for the digging power bar UI. |

## Example

```lua
local digPowerOffsetX, digPowerOffsetY = GetDigPowerBarUIPosition()
self.digPowerControl:SetAnchor(CENTER, GuiRoot, TOPLEFT, digPowerOffsetX, digPowerOffsetY)
