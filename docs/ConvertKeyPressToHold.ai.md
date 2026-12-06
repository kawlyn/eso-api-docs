+++
title = "ConvertKeyPressToHold"
api_version = "101051"
category = "General"
+++

# ConvertKeyPressToHold

Converts a key press code to the corresponding hold key code.

## Signature

```lua
ConvertKeyPressToHold(*[KeyCode|#KeyCode]* _key_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| key | [KeyCode|#KeyCode] | The key code to convert. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| holdKey | [KeyCode|#KeyCode] | The converted hold key code. |

## Example

```lua
local holdKey = ConvertKeyPressToHold(key)
if holdKey ~= KEY_INVALID then
    key = holdKey
end
