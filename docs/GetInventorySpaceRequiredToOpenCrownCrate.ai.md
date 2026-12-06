+++
title = "GetInventorySpaceRequiredToOpenCrownCrate"
api_version = "101051"
category = "General"
+++

# GetInventorySpaceRequiredToOpenCrownCrate

Returns the number of inventory slots required to open a specific Crown Crate.

## Signature

```lua
GetInventorySpaceRequiredToOpenCrownCrate(*integer* _crateId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| crateId | integer | The ID of the Crown Crate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| inventorySpaceRequired | integer | The number of inventory slots required to open the specified Crown Crate. |

## Example

```lua
local numSlotsForCrate = GetInventorySpaceRequiredToOpenCrownCrate(currentCrateId)
local freeSlots = GetNumBagFreeSlots(BAG_BACKPACK)
if freeSlots < numSlotsForCrate then
    -- Handle insufficient inventory space
end
