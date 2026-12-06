+++
title = "GetNumIncomingFriendRequests"
api_version = "101051"
category = "General"
+++

# GetNumIncomingFriendRequests

Returns the number of incoming friend requests.

## Signature

```lua
GetNumIncomingFriendRequests()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRequests | integer | The number of incoming friend requests. |

## Example

```lua
for i = 1, GetNumIncomingFriendRequests() do
    -- Process incoming friend requests
end
