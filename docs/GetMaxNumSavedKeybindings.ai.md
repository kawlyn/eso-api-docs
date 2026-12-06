+++
title = "GetMaxNumSavedKeybindings"
api_version = "101051"
category = "General"
+++

# GetMaxNumSavedKeybindings

Returns the maximum number of custom keybindings that can be saved.

## Signature

```lua
GetMaxNumSavedKeybindings()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxNumSavedBindings | integer | The maximum number of custom keybindings that can be saved. |

## Example

```lua
local maxCustomBinds = GetMaxNumSavedKeybindings()
