+++
title = "IsHandlingHardwareEvent"
api_version = "101051"
category = "General"
+++

# IsHandlingHardwareEvent

Checks if the game is currently handling a hardware event.

## Signature

```lua
IsHandlingHardwareEvent()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isHandlingHardwareEvent | bool | Indicates whether the game is handling a hardware event. |

## Example

```lua
if WINDOW_MANAGER:IsHandlingHardwareEvent() then
    PlaySound(SOUNDS.EDIT_CLICK)
end
