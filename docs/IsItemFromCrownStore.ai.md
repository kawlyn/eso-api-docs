+++
title = "IsItemFromCrownStore"
api_version = "101051"
category = "General"
+++

# IsItemFromCrownStore

Returns true if the item in the specified bag and slot is from the Crown Store.

## Signature

```lua
IsItemFromCrownStore(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isFromCrownStore | bool | True if the item is from the Crown Store, otherwise false. |

## Example

```lua
local isCrownStoreItem = IsItemFromCrownStore(bagId, slotIndex)
if isCrownStoreItem then
    -- Handle Crown Store item
end
