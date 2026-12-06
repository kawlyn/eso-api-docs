+++
title = "IsGuildHistoryRequestTargetingEvents"
api_version = "101051"
category = "Guilds"
+++

# IsGuildHistoryRequestTargetingEvents

Checks whether a specific guild history request is targeting events.

## Signature

```lua
IsGuildHistoryRequestTargetingEvents(*integer* _requestId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| requestId | integer | The unique identifier of the guild history request. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isTargetingEvents | bool | True if the request is targeting events, false otherwise. |

## Example

```lua
local isTargetingEvents = IsGuildHistoryRequestTargetingEvents(requestId)
