+++
title = "SetTrackedZoneStoryAssisted"
api_version = "101051"
category = "General"
+++

# SetTrackedZoneStoryAssisted

Sets whether the currently tracked zone story is assisted.

## Signature

```lua
SetTrackedZoneStoryAssisted(bool isAssisted)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| isAssisted | bool | Whether the zone story should be assisted. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ZO_ZoneStories_Manager.SetTrackedZoneStoryAssisted(true)
