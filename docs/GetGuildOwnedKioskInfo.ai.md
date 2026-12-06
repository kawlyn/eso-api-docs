+++
title = "GetGuildOwnedKioskInfo"
api_version = "101051"
category = "Guilds"
+++

# GetGuildOwnedKioskInfo

Returns the name of the kiosk owned by the specified guild, or nil if the guild does not own a kiosk.

## Signature

```lua
GetGuildOwnedKioskInfo(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ownedKioskName | string:nilable | The name of the kiosk owned by the guild, or nil if the guild does not own a kiosk. |

## Example

```lua
local ownedKioskName = GetGuildOwnedKioskInfo(guildId)
if ownedKioskName then
    print("Guild owns kiosk: " .. ownedKioskName)
end
