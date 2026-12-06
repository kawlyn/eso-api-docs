+++
title = "IsGameInWindowedMode"
api_version = "101051"
category = "General"
+++

# IsGameInWindowedMode

Returns a boolean indicating whether the game is currently running in windowed mode.

## Signature

```lua
IsGameInWindowedMode()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
|  |  | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInWindowedMode | bool | True if the game is running in windowed mode, false otherwise. |

## Example

```lua
if IsGameInWindowedMode() then
    ZO_Options_SetOptionInactive(control)
else
    ZO_Options_SetOptionActive(control)
end
