+++
title = "GetTributeInviteInfo"
api_version = "101051"
category = "General"
+++

# GetTributeInviteInfo

Returns information about a current Tribute invite, including the invite state, partner details, and time remaining.

## Signature

```lua
GetTributeInviteInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tributeInviteState | [TributeInviteState] | The current state of the Tribute invite. |
| partnerCharacterName | string | The character name of the invite partner. |
| partnerDisplayName | string | The display name of the invite partner. |
| targetType | [TributePlayerType] | The type of player for the invite. |
| timeRemainingMS | integer | The time remaining for the invite in milliseconds. |

## Example

```lua
local inviteState, inviterCharacterName, inviterDisplayName = GetTributeInviteInfo()
if inviteState == TRIBUTE_INVITE_STATE_INVITE_CONSIDERING then
    -- Handle invite
end
