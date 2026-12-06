+++
title = "SetDesaturation"
api_version = "101051"
category = "General"
+++

# SetDesaturation

Sets the desaturation level of a control, where 0 is fully saturated and 1 is fully desaturated.

## Signature

```lua
SetDesaturation(number desaturation)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| desaturation | number | The desaturation level to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local isLocked = true
local highlightControl = GetControl("MyControl", "Highlight")
highlightControl:SetDesaturation(isLocked and 1 or 0)
