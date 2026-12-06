+++
title = "GetKioskGuildInfo"
api_version = "101051"
category = "Guilds"
+++

# GetKioskGuildInfo

Retrieves information about a guild's kiosk, including banked money, existing bid amounts, total bids, and query results.

## Signature

```lua
GetKioskGuildInfo(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bankedMoney | integer:nilable | The amount of gold in the guild bank. |
| existingBidAmount | integer:nilable | The current bid amount for the kiosk. |
| numTotalBids | integer:nilable | The total number of bids. |
| queryResult | [GuildKioskGuildInfoResult|#GuildKioskGuildInfoResult] | The result of the kiosk query. |

## Example

```lua
local bankedMoney, existingBidAmount, numTotalBids, queryResult = GetKioskGuildInfo(guildId)
if bankedMoney then
    print("Guild banked money: " .. bankedMoney)
end
