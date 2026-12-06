+++
title = "GetFontHeight"
api_version = "101051"
category = "General"
+++

# GetFontHeight

Returns the height of the current font for a control in UI units.

## Signature

```lua
GetFontHeight()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| fontHeightUIUnits | number | The height of the current font in UI units. |

## Example

```lua
local label = CONTROL
label:SetFont("ZoFontGame")
local fontHeight = label:GetFontHeight()
label:SetHeight(fontHeight)
