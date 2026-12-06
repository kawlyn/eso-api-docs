+++
title = "GetNumGuilds"
api_version = "101051"
category = "Guilds"
+++

# GetNumGuilds

Returns the total number of guilds the player belongs to.

## Signature

```lua
GetNumGuilds()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numGuilds | integer | The total number of guilds the player belongs to. |

## Example

```lua
for i = 1, GetNumGuilds() do
    local guildId = GetGuildId(i)
    -- Process guild data
end
