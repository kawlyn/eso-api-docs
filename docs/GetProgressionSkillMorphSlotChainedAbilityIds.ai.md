+++
title = "GetProgressionSkillMorphSlotChainedAbilityIds"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetProgressionSkillMorphSlotChainedAbilityIds

Retrieves the list of ability IDs associated with a specific progression skill morph slot.

## Signature

```lua
GetProgressionSkillMorphSlotChainedAbilityIds(*integer* _progressionId_, *[MorphSlot|#MorphSlot]* _morphSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| progressionId | integer | The progression ID of the skill. |
| morphSlot | [MorphSlot|#MorphSlot] | The morph slot to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the chained ability. |

## Example

```lua
local chainedAbilityIds = {GetProgressionSkillMorphSlotChainedAbilityIds(progressionId, morphSlot)}
