+++
title = "GetNumAssociatedAchievementsForZoneCompletionType"
api_version = "101051"
category = "General"
+++

# GetNumAssociatedAchievementsForZoneCompletionType

Returns the number of achievements associated with a specific zone and completion type.

## Signature

```lua
GetNumAssociatedAchievementsForZoneCompletionType(*integer* _zoneId_, *[ZoneCompletionType|#ZoneCompletionType]* _zoneCompletionType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone. |
| zoneCompletionType | [ZoneCompletionType|#ZoneCompletionType] | The type of zone completion. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numAssociatedAchievements | integer | The number of associated achievements. |

## Example

```lua
local numAchievements = GetNumAssociatedAchievementsForZoneCompletionType(zoneId, completionType)
if numAchievements > 0 then
    -- Logic to handle achievements
end
