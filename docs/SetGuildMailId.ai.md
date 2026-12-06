+++
title = "SetGuildMailId"
api_version = "101051"
category = "Guilds"
+++

# SetGuildMailId

Sets the ID of the guild mail item displayed on the tooltip.

## Signature

```lua
SetGuildMailId(id64 guildMailId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildMailId | id64 | The ID of the guild mail item to display on the tooltip. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local tooltip = GetControl(Tooltip, "InformationTooltip")
local mailId = 1234567890
tooltip:SetGuildMailId(mailId)
