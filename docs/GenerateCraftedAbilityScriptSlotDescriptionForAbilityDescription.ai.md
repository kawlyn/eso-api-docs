+++
title = "GenerateCraftedAbilityScriptSlotDescriptionForAbilityDescription"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GenerateCraftedAbilityScriptSlotDescriptionForAbilityDescription

Generates a script description for a specific scribing slot type of a crafted ability.

## Signature

```lua
GenerateCraftedAbilityScriptSlotDescriptionForAbilityDescription(*integer* _abilityId_, *[ScribingSlot|#ScribingSlot]* _slotType_, *string* _casterUnitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the crafted ability. |
| slotType | [ScribingSlot|#ScribingSlot] | The type of scribing slot to generate the description for. |
| casterUnitTag | string | The unit tag of the caster. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The generated script description string. |

## Example

```lua
local scriptDescription = GenerateCraftedAbilityScriptSlotDescriptionForAbilityDescription(12345, SCRIBING_SLOT_PASSIVE, "player")
