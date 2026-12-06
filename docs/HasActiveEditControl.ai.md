+++
title = "HasActiveEditControl"
api_version = "101051"
category = "General"
+++

# HasActiveEditControl

Checks whether an edit control currently has focus.

## Signature

```lua
function HasActiveEditControl()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasActiveEditControl | bool | Returns true if an edit control has focus, otherwise false. |

## Example

```lua
local shouldKeybindsBeEnabled = not HasActiveEditControl() and g_numDisabledReferences == 0
