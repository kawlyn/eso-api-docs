+++
title = "GetNumGuildKioskActiveBids"
api_version = "101051"
category = "Guilds"
+++

# GetNumGuildKioskActiveBids

Returns the number of active bids for a specific guild kiosk.

## Signature

```lua
GetNumGuildKioskActiveBids(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numBids | integer | The number of active bids. |

## Example

```lua
local numBids = GetNumGuildKioskActiveBids(guildId)
for i = 1, numBids do
    local timeSinceBidS, bidAmount, kioskName, bidderDisplayName = GetGuildKioskActiveBidInfo(guildId, i)
end
