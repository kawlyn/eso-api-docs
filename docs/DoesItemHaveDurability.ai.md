+++
title = "DoesItemHaveDurability"
api_version = "101051"
category = "General"
+++

# DoesItemHaveDurability

Checks if an item in a specific bag and slot has durability.

## Signature

```lua
DoesItemHaveDurability(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | Bag identifier. |
| slotIndex | integer | Slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasDurability | bool | True if the item has durability, false otherwise. |

## Example

```lua
local hasDurability = DoesItemHaveDurability(BAG_BACKPACK, 1)
