+++
title = "GetNumGuildRanks"
api_version = "101051"
category = "Guilds"
+++

# GetNumGuildRanks

Returns the total number of ranks for a specific guild.

## Signature

```lua
GetNumGuildRanks(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRanks | integer | The total number of ranks in the guild. |

## Example

```lua
for i = 1, GetNumGuildRanks(guildId) do
    -- Process rank i
end
