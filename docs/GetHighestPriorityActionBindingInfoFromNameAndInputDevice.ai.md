+++
title = "GetHighestPriorityActionBindingInfoFromNameAndInputDevice"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetHighestPriorityActionBindingInfoFromNameAndInputDevice

Retrieves the highest priority key binding information for a specific action name and input device type.

## Signature

```lua
GetHighestPriorityActionBindingInfoFromNameAndInputDevice(*string* _actionName_, *[PreferredInputDeviceType|#PreferredInputDeviceType]* _preferredInputDeviceType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionName | string | The name of the action to retrieve binding information for. |
| preferredInputDeviceType | [PreferredInputDeviceType|#PreferredInputDeviceType] | The preferred input device type for the binding. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keyCode | [KeyCode|#KeyCode] | The primary key code of the binding. |
| mod1 | [KeyCode|#KeyCode] | The first modifier key code of the binding. |
| mod2 | [KeyCode|#KeyCode] | The second modifier key code of the binding. |
| mod3 | [KeyCode|#KeyCode] | The third modifier key code of the binding. |
| mod4 | [KeyCode|#KeyCode] | The fourth modifier key code of the binding. |

## Example

```lua
local preferredKeybindType = ZO_Keybindings_GetPreferredKeyType(alwaysPreferGamepadMode)
local key, mod1, mod2, mod3, mod4 = GetHighestPriorityActionBindingInfoFromNameAndInputDevice(actionName, preferredKeybindType)

if key == KEY_INVALID then
    return nil
end
