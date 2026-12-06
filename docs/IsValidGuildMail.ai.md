+++
title = "IsValidGuildMail"
api_version = "101051"
category = "Guilds"
+++

# IsValidGuildMail

Checks if a specified guild mail ID is valid.

## Signature

```lua
IsValidGuildMail(*id64* _guildMailId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildMailId | id64 | The ID of the guild mail to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isValid | bool | True if the guild mail exists, false otherwise. |

## Example

```lua
local mailId = StringToId64("12345678901234567890")
if IsValidGuildMail(mailId) then
    print("Mail is valid")
end
