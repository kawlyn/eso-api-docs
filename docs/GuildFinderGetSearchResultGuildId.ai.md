+++
title = "GuildFinderGetSearchResultGuildId"
api_version = "101051"
category = "Guilds"
+++

# GuildFinderGetSearchResultGuildId

Retrieves the guild ID for a specific search result index in the guild finder.

## Signature

```lua
GuildFinderGetSearchResultGuildId(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the search result. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild found at the specified index. |

## Example

```lua
local numResults = GuildFinderGetNumSearchResults()
for i = 1, numResults do
    local foundGuildId = GuildFinderGetSearchResultGuildId(i)
    print(foundGuildId)
end
