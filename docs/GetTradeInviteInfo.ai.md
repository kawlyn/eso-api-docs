+++
title = "GetTradeInviteInfo"
api_version = "101051"
category = "General"
+++

# GetTradeInviteInfo

Retrieves information about a pending trade invite, including the inviter's character name, the time elapsed since the request, and platform details.

## Signature

```lua
GetTradeInviteInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| characterName | string | The name of the character sending the trade invite. |
| millisecondsSinceRequest | integer | The number of milliseconds elapsed since the invite was sent. |
| crossplayDisplayName | string | The crossplay display name of the inviter. |
| platformDisplayName | string | The platform display name of the inviter. |

## Example

```lua
local inviterCharacterName, aMillisecondsSinceRequest, inviterCrossplayDisplayName, inviterPlatformDisplayName = GetTradeInviteInfo()
