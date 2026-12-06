+++
title = "GetGuildHistoryRequestFlags"
api_version = "101051"
category = "Guilds"
+++

# GetGuildHistoryRequestFlags

Retrieves the flags associated with a specific guild history request ID.

## Signature

```lua
GetGuildHistoryRequestFlags(requestId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| requestId | integer | The ID of the guild history request. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| flags | [GuildHistoryRequestFlags|#GuildHistoryRequestFlags] | The flags for the request. |

## Example

```lua
local flags = GetGuildHistoryRequestFlags(requestId)
