+++
title = "UndecorateDisplayName"
api_version = "101051"
category = "General"
+++

# UndecorateDisplayName

Removes decorations from a display name string.

## Signature

```lua
UndecorateDisplayName(displayName)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name string to remove decorations from. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| undecoratedDisplayName | string | The display name string with decorations removed. |

## Example

```lua
local displayName = "PlayerName [Decorated]"
local undecoratedName = UndecorateDisplayName(displayName)
print(undecoratedName) -- Output: PlayerName
