+++
title = "GetAchievementNumRewards"
api_version = "101051"
category = "General"
+++

# GetAchievementNumRewards

Returns the number of rewards associated with the specified achievement ID.

## Signature

```lua
GetAchievementNumRewards(*integer* _achievementId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRewards | integer | The number of rewards for the achievement. |

## Example

```lua
local achievementId = 12345
local numRewards = GetAchievementNumRewards(achievementId)
if numRewards > 1 then
    print("This achievement has multiple rewards.")
end
