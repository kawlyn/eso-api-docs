+++
title = "IsItemFromCrownCrate"
api_version = "101051"
category = "General"
+++

# IsItemFromCrownCrate

Checks whether the item located at the specified bag and slot index originates from a Crown Crate.

## Signature

```lua
IsItemFromCrownCrate(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isFromCrownCrate | bool | True if the item is from a Crown Crate, otherwise false. |

## Example

```lua
local bagId = INVENTORY_BACKPACK
local slotIndex = 1
if IsItemFromCrownCrate(bagId, slotIndex) then
    print("Item is from a Crown Crate")
end
