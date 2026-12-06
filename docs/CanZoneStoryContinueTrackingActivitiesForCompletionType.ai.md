+++
title = "CanZoneStoryContinueTrackingActivitiesForCompletionType"
api_version = "101051"
category = "General"
+++

# CanZoneStoryContinueTrackingActivitiesForCompletionType

Checks whether tracking activities for a specific zone and completion type can continue.

## Signature

```lua
CanZoneStoryContinueTrackingActivitiesForCompletionType(zoneId, zoneCompletionType, zoneCompletionTypeIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | None |
| zoneCompletionType | [ZoneCompletionType|#ZoneCompletionType] | None |
| zoneCompletionTypeIndex | luaindex:nilable | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canContinueTracking | bool | None |

## Example

```lua
local zoneId = 1
local completionType = ZONE_COMPLETION_TYPE_PRIORITY_QUESTS
if not CanZoneStoryContinueTrackingActivitiesForCompletionType(zoneId, completionType) then
    -- Logic for when tracking cannot continue
end
