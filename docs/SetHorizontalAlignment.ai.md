+++
title = "SetHorizontalAlignment"
api_version = "101051"
category = "General"
+++

# SetHorizontalAlignment

Sets the horizontal alignment of the text within a control.

## Signature

```lua
SetHorizontalAlignment(horizontalAlign)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| horizontalAlign | TextAlignment | The alignment to apply to the text. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local mainText = GetControl(1, "MainText")
mainText:SetHorizontalAlignment(TEXT_ALIGN_CENTER)
