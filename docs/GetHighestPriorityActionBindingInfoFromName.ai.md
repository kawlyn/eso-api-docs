+++
title = "GetHighestPriorityActionBindingInfoFromName"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetHighestPriorityActionBindingInfoFromName

Retrieves the key codes and modifier keys for a specific action name, prioritizing gamepad bindings if requested.

## Signature

```lua
GetHighestPriorityActionBindingInfoFromName(string actionName, bool preferGamepad)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionName | string | The name of the action to look up. |
| preferGamepad | bool | Whether to prioritize gamepad bindings over keyboard bindings. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keyCode | KeyCode | The primary key code. |
| mod1 | KeyCode | The first modifier key code. |
| mod2 | KeyCode | The second modifier key code. |
| mod3 | KeyCode | The third modifier key code. |
| mod4 | KeyCode | The fourth modifier key code. |

## Example

```lua
local USE_KEYBOARD = false
local key, mod1, mod2, mod3, mod4 = GetHighestPriorityActionBindingInfoFromName("UI_SHORTCUT_RIGHT_TRIGGER", USE_KEYBOARD)
if IsKeyDown(key) then
    return DIGITAL_BUTTON_MAGNITUDE
end
