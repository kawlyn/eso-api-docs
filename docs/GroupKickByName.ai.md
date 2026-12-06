+++
title = "GroupKickByName"
api_version = "101051"
category = "Group & Instance"
+++

# GroupKickByName

Kicks a player from the group by their character or display name.

## Signature

```lua
GroupKickByName(*string* _characterOrDisplayName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| characterOrDisplayName | string | The character or display name of the player to kick. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
GroupKickByName("PlayerName")
