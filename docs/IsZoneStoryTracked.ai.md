+++
title = "IsZoneStoryTracked"
api_version = "101051"
category = "General"
+++

# IsZoneStoryTracked

Checks whether a zone story is currently being tracked by the player.

## Signature

```lua
IsZoneStoryTracked()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
|  |  | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isTracked | bool | True if a zone story is currently being tracked, false otherwise. |

## Example

```lua
if IsZoneStoryTracked() then
    ClearTrackedZoneStory()
end
