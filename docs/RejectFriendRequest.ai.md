+++
title = "RejectFriendRequest"
api_version = "101051"
category = "General"
+++

# RejectFriendRequest

Rejects a friend request for the specified player display name.

## Signature

```lua
RejectFriendRequest(*string* _displayName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the player whose friend request is being rejected. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local playerName = "ExamplePlayer"
RejectFriendRequest(playerName)
