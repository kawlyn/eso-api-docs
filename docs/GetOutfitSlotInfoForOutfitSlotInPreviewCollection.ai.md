+++
title = "GetOutfitSlotInfoForOutfitSlotInPreviewCollection"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetOutfitSlotInfoForOutfitSlotInPreviewCollection

Returns information about an outfit slot in the preview collection, including the collectible definition ID, item material index, and dye definition IDs.

## Signature

```lua
GetOutfitSlotInfoForOutfitSlotInPreviewCollection(*[OutfitSlot|#OutfitSlot]* _outfitSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| outfitSlot | [OutfitSlot|#OutfitSlot] | The outfit slot to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleDefId | integer | The collectible definition ID. |
| itemMaterialIndex | luaindex:nilable | The item material index. |
| primaryDyeDefId | integer | The primary dye definition ID. |
| secondaryDyeDefId | integer | The secondary dye definition ID. |
| accentDyeDefId | integer | The accent dye definition ID. |

## Example

No examples found in call sites.
