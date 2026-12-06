+++
title = "IsKeyCodeGamepadKey"
api_version = "101051"
category = "General"
+++

# IsKeyCodeGamepadKey

Determines if a specified key code corresponds to a gamepad input.

## Signature

```lua
IsKeyCodeGamepadKey(*[KeyCode|#KeyCode]* _key_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| key | [KeyCode|#KeyCode] | The key code to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isGamepadKey | bool | `true` if the key is a gamepad key, otherwise `false`. |

## Example

```lua
local key = GetActionBindingInfo(layerIndex, categoryIndex, actionIndex, bindingIndex)
if key ~= KEY_INVALID then
    if IsKeyCodeGamepadKey(key) then
        return ZO_Keybindings_GenerateIconKeyMarkup(key)
    end
end
