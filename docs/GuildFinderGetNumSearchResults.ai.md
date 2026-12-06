+++
title = "GuildFinderGetNumSearchResults"
api_version = "101051"
category = "Guilds"
+++

# GuildFinderGetNumSearchResults

Returns the number of search results found.

## Signature

```lua
* GuildFinderGetNumSearchResults()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numResults | integer | The number of search results found. |

## Example

```lua
local numResults = GuildFinderGetNumSearchResults()
for i = 1, numResults do
    local foundGuildId = GuildFinderGetSearchResultGuildId(i)
    table.insert(self.currentFoundGuilds, foundGuildId)
end
