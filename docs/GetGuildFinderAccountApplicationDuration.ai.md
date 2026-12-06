+++
title = "GetGuildFinderAccountApplicationDuration"
api_version = "101051"
category = "Guilds"
+++

# GetGuildFinderAccountApplicationDuration

Returns the time remaining for a specific guild finder application in seconds.

## Signature

```lua
GetGuildFinderAccountApplicationDuration(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the guild finder application. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeRemainingS | integer | The time remaining for the application in seconds. |

## Example

```lua
local timeRemainingS = GetGuildFinderAccountApplicationDuration(data.index)
