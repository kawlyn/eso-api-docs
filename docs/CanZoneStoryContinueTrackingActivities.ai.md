+++
title = "CanZoneStoryContinueTrackingActivities"
api_version = "101051"
category = "General"
+++

# CanZoneStoryContinueTrackingActivities

Determines if the player can continue tracking zone story activities for a specific zone.

## Signature

```lua
function CanZoneStoryContinueTrackingActivities(zoneId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canContinueTracking | bool | True if the player can continue tracking activities, false otherwise. |

## Example

```lua
local zoneId = 1
local canContinueZone = CanZoneStoryContinueTrackingActivities(zoneId)
if canContinueZone then
    -- Logic to continue tracking
end
