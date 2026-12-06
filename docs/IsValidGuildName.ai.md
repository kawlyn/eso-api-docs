+++
title = "IsValidGuildName"
api_version = "101051"
category = "Guilds"
+++

# IsValidGuildName

Checks a string against guild naming rules and returns a table of violation codes if the name is invalid.

## Signature

```lua
IsValidGuildName(string guildName)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildName | string | The name to validate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| violationCode | [NamingError|#NamingError] | A table of NamingError values if the name is invalid, or an empty table if valid. |

## Example

```lua
local violations = { IsValidGuildName("MyGuild") }
