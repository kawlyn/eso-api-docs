+++
title = "IsItemBound"
api_version = "101051"
category = "General"
+++

# IsItemBound

Checks whether an item in a specific bag and slot is bound to the player.

## Signature

```lua
IsItemBound(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isBound | bool | True if the item is bound, false otherwise. |

## Example

```lua
local bagId = BAG_BACKPACK
local slotIndex = 1
local isBound = IsItemBound(bagId, slotIndex)
if not isBound then
    print("Item is not bound")
end
