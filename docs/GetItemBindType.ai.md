+++
title = "GetItemBindType"
api_version = "101051"
category = "General"
+++

# GetItemBindType

Returns the bind type of an item in a specific inventory slot.

## Signature

```lua
GetItemBindType(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bindType | [BindType|#BindType] | The bind type of the item. |

## Example

```lua
local bindType = GetItemBindType(bagId, slotIndex)
