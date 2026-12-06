+++
title = "GetIncomingFriendRequestInfo"
api_version = "101051"
category = "General"
+++

# GetIncomingFriendRequestInfo

Retrieves information about an incoming friend request at the specified index.

## Signature

```lua
GetIncomingFriendRequestInfo(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the incoming friend request. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the friend request sender. |
| secsSinceRequest | integer | The number of seconds since the request was sent. |
| message | string | The message associated with the friend request. |

## Example

```lua
for i = 1, GetNumIncomingFriendRequests() do
    local displayName, secsSinceRequest, message = GetIncomingFriendRequestInfo(i)
    print(displayName)
end
