+++
title = "RequestMoreGuildHistoryEvents"
api_version = "101051"
category = "Guilds"
+++

# RequestMoreGuildHistoryEvents

Requests additional guild history events based on the specified request ID and optional event boundaries, returning the current ready state of the request.

## Signature

```lua
RequestMoreGuildHistoryEvents(*integer* _requestId_, *bool* _queueRequestIfOnCooldown_, *integer53:nilable* _targetNewestEventId_, *integer53:nilable* _targetOldestEventId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| requestId | integer | Identifies the specific guild history request. |
| queueRequestIfOnCooldown | bool | If true, queues the request if the request is currently on cooldown. |
| targetNewestEventId | integer53:nilable | The ID of the newest event to target. |
| targetOldestEventId | integer53:nilable | The ID of the oldest event to target. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| readyState | [GuildHistoryDataReadyState|#GuildHistoryDataReadyState] | The ready state of the guild history data request. |

## Example

```lua
local requestId = 12345
local queueRequestIfOnCooldown = true
local newestEventId = 67890
local oldestEventId = 11111
local readyState = RequestMoreGuildHistoryEvents(requestId, queueRequestIfOnCooldown, newestEventId, oldestEventId)
