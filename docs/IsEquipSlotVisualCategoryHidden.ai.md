+++
title = "IsEquipSlotVisualCategoryHidden"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsEquipSlotVisualCategoryHidden

Determines whether a specific equipment visual category is hidden for a given actor category.

## Signature

```lua
IsEquipSlotVisualCategoryHidden(*[EquipSlotVisualCategory|#EquipSlotVisualCategory]* _equipSlotVisualCategory_, *[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| equipSlotVisualCategory | EquipSlotVisualCategory | The visual category of the equipment slot to check. |
| actorCategory | GameplayActorCategory | The category of the actor to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isHidden | bool | True if the category is hidden, false otherwise. |

## Example

```lua
local isApparelHidden = IsEquipSlotVisualCategoryHidden(EQUIP_SLOT_VISUAL_CATEGORY_APPAREL, GAMEPLAY_ACTOR_CATEGORY_PLAYER)
if isApparelHidden then
    -- Handle hidden state
end
