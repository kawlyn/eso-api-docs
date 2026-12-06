+++
title = "QueueCOD"
api_version = "101051"
category = "General"
+++

# QueueCOD

Queues a Cash on Delivery amount for a mail attachment.

## Signature

```lua
QueueCOD(*integer* _amount_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| amount | integer | The amount of gold to be sent as Cash on Delivery. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
QueueCOD(500)
