+++
title = "RequestGuildFinderAttributesForGuild"
api_version = "101051"
category = "Guilds"
+++

# RequestGuildFinderAttributesForGuild

Requests guild finder attributes for a specific guild ID and returns a boolean indicating if the request was successful.

## Signature

```lua
RequestGuildFinderAttributesForGuild(integer guildId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to request attributes for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requested | bool | Indicates whether the request was successfully initiated. |

## Example

```lua
local didRequest = RequestGuildFinderAttributesForGuild(guildId)

if didRequest then
    -- Handle successful request
end
