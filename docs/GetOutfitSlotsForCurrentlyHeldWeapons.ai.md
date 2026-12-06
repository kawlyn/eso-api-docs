+++
title = "GetOutfitSlotsForCurrentlyHeldWeapons"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetOutfitSlotsForCurrentlyHeldWeapons

Returns the outfit slots currently equipped on the main and off-hand weapons for a specified actor category.

## Signature

```lua
GetOutfitSlotsForCurrentlyHeldWeapons(*[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The actor category to check, such as the player or a companion. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mainHandOutfitSlot | [OutfitSlot|#OutfitSlot]:nilable | The outfit slot currently equipped on the main hand weapon, or nil if none is equipped. |
| offHandOutfitSlot | [OutfitSlot|#OutfitSlot]:nilable | The outfit slot currently equipped on the off-hand weapon, or nil if none is equipped. |

## Example

```lua
local mainHandOutfitSlot, offHandOutfitSlot = GetOutfitSlotsForCurrentlyHeldWeapons(actorCategory)
