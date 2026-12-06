+++
title = "GetTextWidth"
api_version = "101051"
category = "General"
+++

# GetTextWidth

Returns the width of the text currently displayed on the control in UI units.

## Signature

```lua
GetTextWidth()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| stringWidthUIUnits | number | The width of the text in UI units. |

## Example

```lua
local textCalloutWidth = self.control.textCallout:GetTextWidth()
