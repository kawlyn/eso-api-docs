+++
title = "GroupInviteByName"
api_version = "101051"
category = "Group & Instance"
+++

# GroupInviteByName

Invites a player to the player's group using the specified character name or display name.

## Signature

```lua
GroupInviteByName(*string* _characterOrDisplayName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| characterOrDisplayName | string | The character name or display name of the player to invite. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local playerName = "PlayerName"
GroupInviteByName(playerName)
