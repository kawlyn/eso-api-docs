+++
title = "GetGuildHistoryRequestMinCooldownMs"
api_version = "101051"
category = "Guilds"
+++

# GetGuildHistoryRequestMinCooldownMs

Returns the minimum cooldown time in milliseconds required before a guild history request can be made again.

## Signature

```lua
GetGuildHistoryRequestMinCooldownMs()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | - | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| minCooldownMs | integer | The minimum cooldown time in milliseconds. |

## Example

```lua
local minCooldownMs = GetGuildHistoryRequestMinCooldownMs()
print("Minimum cooldown is " .. minCooldownMs .. " milliseconds")
