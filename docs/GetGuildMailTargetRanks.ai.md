+++
title = "GetGuildMailTargetRanks"
api_version = "101051"
category = "Guilds"
+++

# GetGuildMailTargetRanks

Retrieves the ranks associated with a specific guild mail item.

## Signature

```lua
GetGuildMailTargetRanks(id64 guildMailId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildMailId | id64 | The ID of the guild mail item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| targetRanks | integer | A table of rank indices associated with the guild mail. |

## Example

```lua
local guildMailId = 1234567890
local targetRanks = { GetGuildMailTargetRanks(guildMailId) }
for _, rank in ipairs(targetRanks) do
    print(rank)
end
