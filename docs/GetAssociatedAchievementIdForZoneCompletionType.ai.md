+++
title = "GetAssociatedAchievementIdForZoneCompletionType"
api_version = "101051"
category = "General"
+++

# GetAssociatedAchievementIdForZoneCompletionType

Returns the achievement ID associated with a specific zone completion type and index.

## Signature

```lua
GetAssociatedAchievementIdForZoneCompletionType(*integer* _zoneId_, *[ZoneCompletionType|#ZoneCompletionType]* _zoneCompletionType_, *luaindex* _associatedAchievementIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | None |
| zoneCompletionType | [ZoneCompletionType|#ZoneCompletionType] | None |
| associatedAchievementIndex | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| associatedAchievementId | integer | None |

## Example

```lua
local achievementId = GetAssociatedAchievementIdForZoneCompletionType(zoneId, completionType, tooltipIndex)
