+++
title = "IsGuildHistoryRequestComplete"
api_version = "101051"
category = "Guilds"
+++

# IsGuildHistoryRequestComplete

Checks if a guild history request with the specified ID is complete.

## Signature

```lua
IsGuildHistoryRequestComplete(requestId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| requestId | integer | The ID of the guild history request. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isComplete | bool | True if the request is complete, false otherwise. |

## Example

```lua
if IsGuildHistoryRequestComplete(requestId) then
    -- Handle completion
end
