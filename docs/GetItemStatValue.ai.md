+++
title = "GetItemStatValue"
api_version = "101051"
category = "General"
+++

# GetItemStatValue

Returns the stat value of the item located in the specified slot.

## Signature

```lua
GetItemStatValue(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | Bag identifier. |
| slotIndex | integer | Slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| statValue | integer | The stat value of the item. |

## Example

```lua
local value = GetItemStatValue(BAG_BACKPACK, 0)
