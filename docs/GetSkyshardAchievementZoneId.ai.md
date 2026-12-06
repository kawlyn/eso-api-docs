+++
title = "GetSkyshardAchievementZoneId"
api_version = "101051"
category = "General"
+++

# GetSkyshardAchievementZoneId

Returns the zone ID associated with a skyshard achievement ID.

## Signature

```lua
GetSkyshardAchievementZoneId(achievementId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the skyshard achievement. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The zone ID associated with the achievement, or 0 if the achievement is not zone-specific. |

## Example

```lua
local achievementId = 12345
local zoneId = GetSkyshardAchievementZoneId(achievementId)
if zoneId ~= 0 then
    print("Zone ID is: " .. zoneId)
end
