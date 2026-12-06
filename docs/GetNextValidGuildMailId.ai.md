+++
title = "GetNextValidGuildMailId"
api_version = "101051"
category = "Guilds"
+++

# GetNextValidGuildMailId

Returns the next valid guild mail ID after the specified ID.

## Signature

```lua
GetNextValidGuildMailId(*id64:nilable* _lastGuildMailId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastGuildMailId | id64:nilable | The last guild mail ID to check from. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextGuildMailId | id64:nilable | The next valid guild mail ID, or nil if none exist. |

## Example

```lua
local lastId = 12345
local nextId = GetNextValidGuildMailId(lastId)
