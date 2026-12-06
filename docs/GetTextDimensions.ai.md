+++
title = "GetTextDimensions"
api_version = "101051"
category = "General"
+++

# GetTextDimensions

Returns the width and height of the text currently displayed on the control.

## Signature

```lua
GetTextDimensions()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| stringWidthUIUnits | number | The width of the text in UI units. |
| stringHeightUIUnits | number | The height of the text in UI units. |

## Example

```lua
local textWidth = control:GetTextDimensions()
