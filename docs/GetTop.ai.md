+++
title = "GetTop"
api_version = "101051"
category = "General"
+++

# GetTop

Retrieves the Y-coordinate of the top edge of a control relative to its parent.

## Signature

```lua
GetTop()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| top | number | The Y-coordinate of the top edge of the control. |

## Example

```lua
local yUI = self.control:GetTop()
local bottomUISpace = editControl:GetTop() + bottomControlSpace
