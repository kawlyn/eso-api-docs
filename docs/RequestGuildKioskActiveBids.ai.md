+++
title = "RequestGuildKioskActiveBids"
api_version = "101051"
category = "Guilds"
+++

# RequestGuildKioskActiveBids

Requests the active bids for a specific guild kiosk.

## Signature

```lua
RequestGuildKioskActiveBids(integer guildId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | SocialActionResult | The result of the request. |

## Example

```lua
local result = RequestGuildKioskActiveBids(12345)
