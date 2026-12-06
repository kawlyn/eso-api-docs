+++
title = "GetSmithingStationItemSetIdFromItem"
api_version = "101051"
category = "General"
+++

# GetSmithingStationItemSetIdFromItem

Returns the ID of the item set associated with a smithing station item found at the specified bag and slot index.

## Signature

```lua
GetSmithingStationItemSetIdFromItem(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | Bag ID of the inventory container. |
| slotIndex | integer | Slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The ID of the item set associated with the smithing station item. |

## Example

```lua
local virtualInventoryList = PLAYER_INVENTORY:GenerateListOfVirtualStackedItems(INVENTORY_BACKPACK, CanItemBeConsumedByConsolidatedStation)
for itemId, itemInfo in pairs(virtualInventoryList) do
    local itemSetId = GetSmithingStationItemSetIdFromItem(itemInfo.bag, itemInfo.index)
end
