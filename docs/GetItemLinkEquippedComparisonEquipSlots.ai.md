+++
title = "GetItemLinkEquippedComparisonEquipSlots"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetItemLinkEquippedComparisonEquipSlots

Returns the equip slots where the item link is currently equipped.

## Signature

```lua
GetItemLinkEquippedComparisonEquipSlots(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check for equipped slots. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| equipSlot1 | EquipSlot | The first equip slot where the item is equipped. |
| equipSlot2 | EquipSlot | The second equip slot where the item is equipped. |

## Example

```lua
local equipSlot1, equipSlot2 = GetItemLinkEquippedComparisonEquipSlots(itemLink)
local showEquipSlot = showSecondSlot and equipSlot2 or equipSlot1
if showEquipSlot ~= EQUIP_SLOT_NONE then
    -- logic
end
