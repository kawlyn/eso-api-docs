+++
title = "GetAchievementPersistenceLevel"
api_version = "101051"
category = "General"
+++

# GetAchievementPersistenceLevel

Retrieves the persistence level of an achievement, indicating whether it is shared or character-specific.

## Signature

```lua
GetAchievementPersistenceLevel(achievementId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| persistenceLevel | [AchievementPersistenceLevel](#AchievementPersistenceLevel) | The persistence level of the achievement. |

## Example

```lua
local persistenceLevel = GetAchievementPersistenceLevel(achievementId)
local isCharacterPersistent = persistenceLevel == ACHIEVEMENT_PERSISTENCE_CHARACTER
