+++
title = "GuildFinderRequestSearch"
api_version = "101051"
category = "Guilds"
+++

# GuildFinderRequestSearch

Requests a guild finder search and returns a search ID.

## Signature

```lua
GuildFinderRequestSearch()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| searchId | integer:nilable | The ID of the requested search. |

## Example

```lua
local searchId = GuildFinderRequestSearch()
if searchId ~= nil then
    -- Handle search ID
end
