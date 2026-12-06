+++
title = "GetEndColor"
api_version = "101051"
category = "General"
+++

# GetEndColor

Returns the RGBA color values for the end of a timer bar segment.

## Signature

```lua
function GetEndColor()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| endR | number | The red component of the end color. |
| endG | number | The green component of the end color. |
| endB | number | The blue component of the end color. |
| endA | number | The alpha component of the end color. |

## Example

```lua
local r, g, b, a = timerBarSegment:GetEndColor()
