+++
title = "IsItemStolen"
api_version = "101051"
category = "General"
+++

# IsItemStolen

Determines if an item in a specific bag and slot is stolen.

## Signature

```lua
IsItemStolen(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemStolen | bool | True if the item is stolen, false otherwise. |

## Example

```lua
local isStolen = IsItemStolen(BAG_BACKPACK, 1)
