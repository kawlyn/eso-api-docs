+++
title = "GetItemLinkComparisonEquipSlots"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetItemLinkComparisonEquipSlots

Returns the equip slots where an item can be equipped based on the provided item link.

## Signature

```lua
GetItemLinkComparisonEquipSlots(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string to analyze. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| equipSlot1 | EquipSlot | The first equip slot. |
| equipSlot2 | EquipSlot | The second equip slot. |

## Example

```lua
function GetComparisonEquipSlotsFromItemLink(itemLink)
    local equipSlot1, equipSlot2 = GetItemLinkComparisonEquipSlots(itemLink)
    if equipSlot1 == EQUIP_SLOT_NONE then
        equipSlot1 = nil
    end
    if equipSlot2 == EQUIP_SLOT_NONE then
        equipSlot2 = nil
    end
end
