+++
title = "IsZoneStoryStarted"
api_version = "101051"
category = "General"
+++

# IsZoneStoryStarted

Checks whether a zone story has started for a given zone ID.

## Signature

```lua
IsZoneStoryStarted(*integer* _zoneId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The zone ID to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isStarted | bool | True if the zone story has started, false otherwise. |

## Example

```lua
if IsZoneStoryStarted(zoneId) then
    print("Story has started.")
else
    print("Story has not started.")
end
