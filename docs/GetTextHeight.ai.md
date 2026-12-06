+++
title = "GetTextHeight"
api_version = "101051"
category = "General"
+++

# GetTextHeight

Returns the height of the text in UI units.

## Signature

```lua
GetTextHeight()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| stringHeightUIUnits | number | Returns the height of the text in UI units. |

## Example

```lua
self.sizerLabel:SetText(description)
local descriptionHeight = self.sizerLabel:GetTextHeight() + 18
