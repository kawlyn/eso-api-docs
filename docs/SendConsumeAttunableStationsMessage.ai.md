+++
title = "SendConsumeAttunableStationsMessage"
api_version = "101051"
category = "General"
+++

# SendConsumeAttunableStationsMessage

Sends a message to consume attunable stations after successfully adding items.

## Signature

```lua
SendConsumeAttunableStationsMessage()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| wasMessageSent | bool | Indicates whether the message was sent. |

## Example

```lua
if addedAllItems then
    SendConsumeAttunableStationsMessage()
end
