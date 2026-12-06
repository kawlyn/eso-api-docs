+++
title = "GetAchievementName"
api_version = "101051"
category = "General"
+++

# GetAchievementName

Retrieves the localized name of an achievement given its unique identifier.

## Signature

```lua
GetAchievementName(*integer* _achievementId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The unique identifier of the achievement. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The localized name of the achievement. |

## Example

```lua
local achievementId = 12345
local name = GetAchievementName(achievementId)
