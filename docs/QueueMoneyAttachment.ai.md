+++
title = "QueueMoneyAttachment"
api_version = "101051"
category = "General"
+++

# QueueMoneyAttachment

Queues a specified amount of gold to be attached to a mail.

## Signature

```lua
QueueMoneyAttachment(*integer* _amount_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| amount | integer | The amount of gold to attach to the mail. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
QueueMoneyAttachment(1000)
