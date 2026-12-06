+++
title = "GetAchievementTimestamp"
api_version = "101051"
category = "General"
+++

# GetAchievementTimestamp

Returns the timestamp when the specified achievement was completed.

## Signature

```lua
GetAchievementTimestamp(*integer* _achievementId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The unique ID of the achievement. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timestamp | integer53 | The timestamp of when the achievement was completed. |

## Example

```lua
local timestamp = GetAchievementTimestamp(id)
