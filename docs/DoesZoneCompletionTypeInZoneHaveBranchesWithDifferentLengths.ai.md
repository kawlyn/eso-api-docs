+++
title = "DoesZoneCompletionTypeInZoneHaveBranchesWithDifferentLengths"
api_version = "101051"
category = "General"
+++

# DoesZoneCompletionTypeInZoneHaveBranchesWithDifferentLengths

Checks if a specific zone completion type has branches with different lengths to determine the correct text format for activity completion values.

## Signature

```lua
DoesZoneCompletionTypeInZoneHaveBranchesWithDifferentLengths(*integer* _zoneId_, *[ZoneCompletionType|#ZoneCompletionType]* _zoneCompletionType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone. |
| zoneCompletionType | [ZoneCompletionType|#ZoneCompletionType] | The type of zone completion to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasBranchesWithDifferentLengths | bool | True if the branches have different lengths, otherwise false. |

## Example

```lua
if DoesZoneCompletionTypeInZoneHaveBranchesWithDifferentLengths(zoneId, completionType) then
    text = zo_strformat(SI_ZONE_STORY_ACTIVITY_COMPLETION_VALUES_TOTAL_PLUS, numCompletedActivities, totalActivities)
else
    text = zo_strformat(SI_ZONE_STORY_ACTIVITY_COMPLETION_VALUES, numCompletedActivities, totalActivities)
end
