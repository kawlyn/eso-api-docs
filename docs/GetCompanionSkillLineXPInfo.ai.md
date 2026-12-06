+++
title = "GetCompanionSkillLineXPInfo"
api_version = "101051"
category = "General"
+++

# GetCompanionSkillLineXPInfo

Retrieves the experience points for a companion skill line, including the current, last rank, and next rank thresholds.

## Signature

```lua
GetCompanionSkillLineXPInfo(*integer* _skillLineId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | The ID of the companion skill line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| lastRankXP | integer | The experience points required to reach the last rank. |
| nextRankXP | integer | The experience points required to reach the next rank. |
| currentXP | integer | The current experience points of the skill line. |

## Example

```lua
local lastRankXP, nextRankXP, currentXP = GetCompanionSkillLineXPInfo(1)
