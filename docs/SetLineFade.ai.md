+++
title = "SetLineFade"
api_version = "101051"
category = "General"
+++

# SetLineFade

Sets the timing parameters for fading lines in a text buffer.

## Signature

```lua
SetLineFade(number timeBeforeLineFadeBegins, number timeForLineToFade)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| timeBeforeLineFadeBegins | number | The time before the line begins to fade. |
| timeForLineToFade | number | The time it takes for the line to fade completely. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
buffer:SetLineFade(3, 2)
