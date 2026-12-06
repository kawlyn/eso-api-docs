+++
title = "AreDyeChannelsDyeableForOutfitSlotData"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# AreDyeChannelsDyeableForOutfitSlotData

Returns whether dye channels are dyeable for a specific outfit slot.

## Signature

```lua
AreDyeChannelsDyeableForOutfitSlotData(actorCategory, outfitSlot, collectibleId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The actor category of the outfit owner. |
| outfitSlot | [OutfitSlot|#OutfitSlot] | The outfit slot to check. |
| collectibleId | integer | The collectible ID associated with the outfit slot. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| primary | bool | True if the primary dye channel is dyeable. |
| secondary | bool | True if the secondary dye channel is dyeable. |
| accent | bool | True if the accent dye channel is dyeable. |

## Example

```lua
local actorCategory = GAMEPLAY_ACTOR_CATEGORY_PLAYER
local outfitSlot = OUTFIT_SLOT_CHEST
local collectibleId = 12345
local primary, secondary, accent = AreDyeChannelsDyeableForOutfitSlotData(actorCategory, outfitSlot, collectibleId)
