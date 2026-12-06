+++
title = "GetOutfitSlotInfo"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetOutfitSlotInfo

Retrieves information about the collectible, material, and dyes assigned to a specific outfit slot for a given actor category and index.

## Signature

```lua
GetOutfitSlotInfo([GameplayActorCategory|#GameplayActorCategory] actorCategory, luaindex outfitIndex, [OutfitSlot|#OutfitSlot] outfitSlot)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The category of the actor (e.g., player, companion). |
| outfitIndex | luaindex | The index of the outfit. |
| outfitSlot | [OutfitSlot|#OutfitSlot] | The specific slot within the outfit (e.g., body, head). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The collectible ID associated with the outfit slot. |
| itemMaterialIndex | luaindex:nilable | The index of the item material, or nil if none is set. |
| primaryDyeId | integer | The ID of the primary dye color. |
| secondaryDyeId | integer | The ID of the secondary dye color. |
| accentDyeId | integer | The ID of the accent dye color. |

## Example

```lua
local collectibleId, itemMaterialIndex, primaryDyeId, secondaryDyeId, accentDyeId = GetOutfitSlotInfo(PLAYER_ACTOR_CATEGORY, 1, OUTFIT_SLOT_BODY)
