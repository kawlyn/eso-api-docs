+++
title = "SetChampionSkill"
api_version = "101051"
category = "General"
+++

# SetChampionSkill

Sets the champion skill data displayed on the ChampionSkillTooltip.

## Signature

```lua
SetChampionSkill(championSkillId, numPendingPoints, nextJumpPoint, isPendingSlotted)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillId | integer | The ID of the champion skill. |
| numPendingPoints | integer | The number of pending points to allocate. |
| nextJumpPoint | integer | The next point jump level. |
| isPendingSlotted | bool | Whether the skill is currently slotted. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ChampionSkillTooltip:SetChampionSkill(skillId, pendingPoints, nextJump, isSlotted)
