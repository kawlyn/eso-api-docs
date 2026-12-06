+++
title = "IsShiftKeyDown"
api_version = "101051"
category = "General"
+++

# IsShiftKeyDown

Checks if the Shift key is currently pressed.

## Signature

```lua
IsShiftKeyDown()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isShiftDown | bool | True if the Shift key is pressed, false otherwise. |

## Example

```lua
if IsShiftKeyDown() then
    control.system:FindPreviousTargetForCurrentChannel()
else
    control.system:FindNextTargetForCurrentChannel()
end
