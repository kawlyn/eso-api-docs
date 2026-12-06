+++
title = "GetDesiredWidth"
api_version = "101051"
category = "General"
+++

# GetDesiredWidth

Returns the desired width of the UI element.

## Signature

```lua
GetDesiredWidth()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| width | number | Desired width of the UI element. |

## Example

```lua
local checkboxWidth, checkboxHeight = menuEntry.checkbox:GetDesiredWidth(), menuEntry.checkbox:GetDesiredHeight()
