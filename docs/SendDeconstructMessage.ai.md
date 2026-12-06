+++
title = "SendDeconstructMessage"
api_version = "101051"
category = "General"
+++

# SendDeconstructMessage

Sends the deconstruct message to the server and returns whether the message was successfully sent.

## Signature

```lua
SendDeconstructMessage()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| wasMessageSent | bool | Indicates if the message was successfully sent. |

## Example

```lua
PrepareDeconstructMessage()
if AddItemToDeconstructMessage(bagId, slotIndex, 1) then
    SendDeconstructMessage()
end
