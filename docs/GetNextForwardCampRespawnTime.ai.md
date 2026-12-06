+++
title = "GetNextForwardCampRespawnTime"
api_version = "101051"
category = "General"
+++

# GetNextForwardCampRespawnTime

Returns the time in milliseconds until the next forward camp respawns.

## Signature

```lua
GetNextForwardCampRespawnTime()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextForwardCampRespawnTime | integer | The time in milliseconds until the next forward camp respawns. |

## Example

```lua
g_nextRespawnTimeMS = GetNextForwardCampRespawnTime()
