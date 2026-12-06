+++
title = "GetNumChatContainers"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# GetNumChatContainers

Returns the total number of chat containers currently active.

## Signature

```lua
GetNumChatContainers()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numContainers | integer | The total number of chat containers. |

## Example

```lua
local count = GetNumChatContainers()
