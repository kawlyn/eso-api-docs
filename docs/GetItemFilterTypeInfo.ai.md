+++
title = "GetItemFilterTypeInfo"
api_version = "101051"
category = "General"
+++

# GetItemFilterTypeInfo

Returns the filter type(s) associated with a specific item slot.

## Signature

```lua
*GetItemFilterTypeInfo(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)*
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemFilterType | [ItemFilterType|#ItemFilterType] | The filter type(s) for the item slot. |

## Example

```lua
local filterTypes = { GetItemFilterTypeInfo(BAG_BACKPACK, 0) }
