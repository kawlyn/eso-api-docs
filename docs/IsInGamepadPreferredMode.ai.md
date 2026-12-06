+++
title = "IsInGamepadPreferredMode"
api_version = "101051"
category = "General"
+++

# IsInGamepadPreferredMode

Checks whether the user has selected gamepad as their preferred input method.

## Signature

```lua
IsInGamepadPreferredMode()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| inGamepadPreferredMode | bool | True if gamepad is the preferred input method, otherwise false. |

## Example

```lua
if IsInGamepadPreferredMode() then
    -- Logic for gamepad preferred mode
else
    -- Logic for mouse preferred mode
end
