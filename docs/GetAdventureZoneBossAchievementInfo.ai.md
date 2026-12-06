+++
title = "GetAdventureZoneBossAchievementInfo"
api_version = "101051"
category = "General"
+++

# GetAdventureZoneBossAchievementInfo

Retrieves the achievement ID and criterion index for a specific adventure zone boss.

## Signature

```lua
GetAdventureZoneBossAchievementInfo(*[AdventureZoneBoss|#AdventureZoneBoss]* _boss_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| boss | AdventureZoneBoss | The adventure zone boss to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The achievement ID associated with the boss. |
| achievementCriterionIndex | luaindex | The criterion index for the achievement. |

## Example

```lua
local achievementId, criterionIndex = GetAdventureZoneBossAchievementInfo(boss)
if achievementId > 0 then
    local _, numCompleted, numRequired = GetAchievementCriterion(achievementId, criterionIndex)
    return numCompleted == numRequired
end
