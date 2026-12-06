+++
title = "GetOutgoingFriendRequestInfo"
api_version = "101051"
category = "General"
+++

# GetOutgoingFriendRequestInfo

Returns information about an outgoing friend request, including the display name, time elapsed since the request, and the note.

## Signature

```lua
GetOutgoingFriendRequestInfo(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the outgoing friend request. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the friend request. |
| secsSinceRequest | integer | The number of seconds since the request was sent. |
| note | string | The note associated with the friend request. |

## Example

No examples found in call sites.
