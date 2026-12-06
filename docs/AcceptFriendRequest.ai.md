+++
title = "AcceptFriendRequest"
api_version = "101051"
category = "General"
+++

# AcceptFriendRequest

Accepts a friend request from the player with the specified display name.

## Signature

```lua
AcceptFriendRequest(*string* _displayName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the player sending the friend request. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
AcceptFriendRequest("PlayerName")
