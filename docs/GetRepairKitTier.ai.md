+++
title = "GetRepairKitTier"
api_version = "101051"
category = "General"
+++

# GetRepairKitTier

Returns the tier of a repair kit item located in the specified bag and slot index.

## Signature

```lua
GetRepairKitTier([Bag|#Bag] bagId, integer slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tier | integer | The tier of the repair kit. |

## Example

```lua
local bagId = INVENTORY_BACKPACK
local slotIndex = 1
local tier = GetRepairKitTier(bagId, slotIndex)
