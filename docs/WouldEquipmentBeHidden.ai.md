+++
title = "WouldEquipmentBeHidden"
api_version = "101051"
category = "General"
+++

# WouldEquipmentBeHidden

Determines if equipment is hidden based on the provided slot and actor category, returning a boolean and the visual layer responsible.

## Signature

```lua
WouldEquipmentBeHidden(*[EquipSlot|#EquipSlot]* _equipSlot_, *[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| equipSlot | EquipSlot | The equipment slot to check. |
| actorCategory | GameplayActorCategory | The category of the actor (e.g., player or companion). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isHidden | bool | True if the equipment is hidden. |
| highestPriorityVisualLayerThatIsShowing | VisualLayer | The visual layer that is causing the equipment to be hidden. |

## Example

```lua
local isHidden, highestPriorityVisualLayerThatIsShowing = WouldEquipmentBeHidden(selectedData.equipSlot or EQUIP_SLOT_NONE, GAMEPLAY_ACTOR_CATEGORY_PLAYER)
