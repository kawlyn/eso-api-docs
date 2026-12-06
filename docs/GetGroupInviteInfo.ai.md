+++
title = "GetGroupInviteInfo"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupInviteInfo

Retrieves information about a pending group invite, including the inviter's character name, the time the request was sent, and the inviter's display name.

## Signature

```lua
GetGroupInviteInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| characterName | string | The name of the character sending the invite. |
| millisecondsSinceRequest | integer | The time elapsed since the invite was sent. |
| displayName | string | The display name of the character sending the invite. |

## Example

```lua
local inviterCharacterName, millisecondsSinceRequest, inviterDisplayName = GetGroupInviteInfo()
if inviterCharacterName ~= "" then
    -- Handle pending invite
end
