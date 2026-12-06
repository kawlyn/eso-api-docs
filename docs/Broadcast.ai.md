+++
title = "Broadcast"
api_version = "101051"
category = "General"
+++

# Broadcast

Sends a message string to other clients.

## Signature

```lua
Broadcast(*string* _message_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| message | string | The message string to broadcast. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local syncObject = ...
syncObject:Broadcast("CampaignKey123")
