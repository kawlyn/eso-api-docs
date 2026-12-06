+++
title = "GuildFinderIsSearchOnCooldown"
api_version = "101051"
category = "Guilds"
+++

# GuildFinderIsSearchOnCooldown

Checks whether the guild finder search is currently on cooldown.

## Signature

```lua
GuildFinderIsSearchOnCooldown()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isOnCooldown | bool | True if the search is on cooldown, false otherwise. |

## Example

```lua
return not GuildFinderIsSearchOnCooldown()
