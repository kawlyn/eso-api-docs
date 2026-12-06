+++
title = "IsKeyCodeChordKey"
api_version = "101051"
category = "General"
+++

# IsKeyCodeChordKey

Determines whether a specified key code represents a chord key, which is a combination of keys pressed simultaneously.

## Signature

```lua
IsKeyCodeChordKey(*[KeyCode|#KeyCode]* _key_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| key | [KeyCode](#) | The key code to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isKeyChord | bool | True if the key is a chord key, false otherwise. |

## Example

```lua
if IsKeyCodeChordKey(key) then
    self.forcedComboKey = key
    self:SetCurrentKeys(key, ctrl, alt, shift, command)
end
