+++
title = "GetSelectedGuildBankId"
api_version = "101051"
category = "Guilds"
+++

# GetSelectedGuildBankId

Returns the ID of the guild bank currently selected by the player.

## Signature

```lua
GetSelectedGuildBankId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer:nilable | The ID of the selected guild bank, or nil if no bank is selected. |

## Example

```lua
local guildId = GetSelectedGuildBankId()
if guildId then
    if DoesPlayerHaveGuildPermission(guildId, GUILD_PERMISSION_BANK_DEPOSIT) then
        -- Deposit item
    end
end
