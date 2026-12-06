+++
title = "IsRuneKnown"
api_version = "101051"
category = "General"
+++

# IsRuneKnown

Checks whether a specific item ID corresponds to a known rune.

## Signature

```lua
IsRuneKnown(*integer* _itemId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemId | integer | The item ID of the rune to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isKnown | bool | True if the rune is known, false otherwise. |

## Example

```lua
local itemId = 12345
local isKnown = IsRuneKnown(itemId)
if isKnown then
    print("Rune is known")
end
