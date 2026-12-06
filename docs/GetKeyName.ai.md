+++
title = "GetKeyName"
api_version = "101051"
category = "General"
+++

# GetKeyName

Returns the string name of a key code.

## Signature

```lua
GetKeyName(*[KeyCode|#KeyCode]* _keyCode_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keyCode | [KeyCode|#KeyCode] | The key code to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keyName | string | The string name of the key. |

## Example

```lua
local keyName = GetKeyName(keyCode)
ZO_Keybindings_GenerateTextWideKeyMarkup(keyName)
