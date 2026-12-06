+++
title = "RequestDeleteGuildMail"
api_version = "101051"
category = "Guilds"
+++

# RequestDeleteGuildMail

Requests the deletion of a specific guild mail item.

## Signature

```lua
RequestDeleteGuildMail(*id64* _guildMailId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildMailId | id64 | The unique identifier of the guild mail to delete. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local mailId = 123456789012345678
RequestDeleteGuildMail(mailId)
