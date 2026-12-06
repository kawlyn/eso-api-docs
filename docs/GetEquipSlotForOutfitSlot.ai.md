+++
title = "GetEquipSlotForOutfitSlot"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetEquipSlotForOutfitSlot

Converts an outfit slot index to the corresponding equipment slot index.

## Signature

```lua
GetEquipSlotForOutfitSlot(*[OutfitSlot|#OutfitSlot]* _outfitSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| outfitSlot | [OutfitSlot|#OutfitSlot] | The index of the outfit slot. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| equipSlot | [EquipSlot|#EquipSlot] | The equipment slot index corresponding to the outfit slot. |

## Example

```lua
local equipSlot = GetEquipSlotForOutfitSlot(1)
