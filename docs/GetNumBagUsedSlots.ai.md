+++
title = "GetNumBagUsedSlots"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetNumBagUsedSlots

Returns the number of slots currently used in the specified bag.

## Signature

```lua
GetNumBagUsedSlots(bagId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The ID of the bag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| usedSlots | integer | The number of used slots in the specified bag. |

## Example

```lua
local usedSlots = GetNumBagUsedSlots(BAG_BACKPACK)
print("Backpack used slots: " .. usedSlots)
