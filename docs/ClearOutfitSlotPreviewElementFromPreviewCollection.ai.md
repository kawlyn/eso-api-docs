+++
title = "ClearOutfitSlotPreviewElementFromPreviewCollection"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# ClearOutfitSlotPreviewElementFromPreviewCollection

Removes a specific outfit slot from the preview collection.

## Signature

```lua
ClearOutfitSlotPreviewElementFromPreviewCollection(*[OutfitSlot|#OutfitSlot]* _outfitSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| outfitSlot | [OutfitSlot|#OutfitSlot] | The outfit slot to remove from the preview collection. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local outfitSlot = 1
ClearOutfitSlotPreviewElementFromPreviewCollection(outfitSlot)
