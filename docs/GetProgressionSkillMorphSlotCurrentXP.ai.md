+++
title = "GetProgressionSkillMorphSlotCurrentXP"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetProgressionSkillMorphSlotCurrentXP

Returns the current experience points for a specific skill progression morph slot.

## Signature

```lua
GetProgressionSkillMorphSlotCurrentXP(*integer* _progressionId_, *[MorphSlot|#MorphSlot]* _morphSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| progressionId | integer | The progression ID of the skill. |
| morphSlot | [MorphSlot|#MorphSlot] | The morph slot to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentXP | integer | The current experience points for the morph slot. |

## Example

```lua
local currentXP = GetProgressionSkillMorphSlotCurrentXP(progressionId, MORPH_SLOT_ACTIVE)
