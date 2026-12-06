+++
title = "GetProgressionSkillMorphSlotAbilityId"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetProgressionSkillMorphSlotAbilityId

Returns the ability ID associated with a specific progression ID and morph slot.

## Signature

```lua
GetProgressionSkillMorphSlotAbilityId(*integer* _progressionId_, *[MorphSlot|#MorphSlot]* _morphSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| progressionId | integer | The progression ID. |
| morphSlot | [MorphSlot|#MorphSlot] | The morph slot to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ability ID corresponding to the specified progression ID and morph slot. |

## Example

```lua
local abilityId = GetProgressionSkillMorphSlotAbilityId(progressionId, MORPH_SLOT_BASE)
