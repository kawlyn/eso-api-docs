+++
title = "GetKeyNarrationText"
api_version = "101051"
category = "General"
+++

# GetKeyNarrationText

Returns the text representation of a key code for accessibility narration.

## Signature

```lua
GetKeyNarrationText(*[KeyCode|#KeyCode]* _keyCode_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keyCode | [KeyCode|#KeyCode] | The key code to get the narration text for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keyName | string | The text representation of the key. |

## Example

```lua
local keyName = GetKeyNarrationText(KEY_LSHIFT)
print(keyName)
