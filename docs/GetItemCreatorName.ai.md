+++
title = "GetItemCreatorName"
api_version = "101051"
category = "General"
+++

# GetItemCreatorName

Returns the name of the creator of the item located in the specified bag and slot.

## Signature

```lua
GetItemCreatorName(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag containing the item. |
| slotIndex | integer | The slot index of the item within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| creatorName | string | The name of the item's creator. |

## Example

```lua
local creatorName = GetItemCreatorName(BAG_BACKPACK, 1)
