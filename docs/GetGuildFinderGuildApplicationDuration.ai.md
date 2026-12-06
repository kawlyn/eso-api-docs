+++
title = "GetGuildFinderGuildApplicationDuration"
api_version = "101051"
category = "Guilds"
+++

# GetGuildFinderGuildApplicationDuration

Returns the remaining time in seconds for a specific guild application.

## Signature

```lua
GetGuildFinderGuildApplicationDuration(integer guildId, luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| index | luaindex | The index of the application. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeRemainingS | integer | The remaining time in seconds. |

## Example

```lua
local timeRemainingS = GetGuildFinderGuildApplicationDuration(guildId, 1)
print("Time remaining: " .. timeRemainingS .. " seconds")
