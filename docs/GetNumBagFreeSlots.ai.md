+++
title = "GetNumBagFreeSlots"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetNumBagFreeSlots

Returns the number of empty slots in the specified bag.

## Signature

```lua
GetNumBagFreeSlots(*[Bag|#Bag]* _bagId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The ID of the bag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| freeSlots | integer | The number of empty slots in the bag. |

## Example

```lua
local freeSlots = GetNumBagFreeSlots(BAG_BACKPACK)
if freeSlots > 0 then
    print("Space available")
end
