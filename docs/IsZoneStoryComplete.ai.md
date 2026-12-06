+++
title = "IsZoneStoryComplete"
api_version = "101051"
category = "General"
+++

# IsZoneStoryComplete

Checks whether the story for a specific zone is complete.

## Signature

```lua
IsZoneStoryComplete(*integer* _zoneId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isComplete | bool | True if the zone story is complete, false otherwise. |

## Example

```lua
local isComplete = IsZoneStoryComplete(zoneId)
if isComplete then
    -- Logic for when the zone story is complete
end
