+++
title = "GetProgressionSkillMorphSlotRankXPExtents"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetProgressionSkillMorphSlotRankXPExtents

Retrieves the experience point (XP) range for a specific rank of a progression skill morph slot.

## Signature

```lua
GetProgressionSkillMorphSlotRankXPExtents(*integer* _progressionId_, *[MorphSlot|#MorphSlot]* _morphSlot_, *integer* _rank_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| progressionId | integer | The ID of the progression skill. |
| morphSlot | [MorphSlot|#MorphSlot] | The morph slot identifier. |
| rank | integer | The rank of the skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| startXP | integer | The starting experience point value for the rank. |
| endXP | integer | The ending experience point value for the rank. |

## Example

```lua
local startXP, endXP = GetProgressionSkillMorphSlotRankXPExtents(progressionId, morphSlot, rank)
